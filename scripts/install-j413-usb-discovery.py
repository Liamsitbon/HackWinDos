#!/usr/bin/env python3
"""Install the exact bounded ARM64 USB discovery candidate on this Mac's existing Asahi ESP."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import plistlib
import re
import shlex
import subprocess
import sys
import uuid

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from tools.j413_boot_log import prepare as prepare_early_log
from tools.verify_install_image import verify

ESP_UUID = '3953DFAE-A571-42D9-9FC7-F962BC4CE923'
IMAGE = ROOT / 'dist/j413/boot-experiment/boot.bin'
IMAGE_SHA256 = '817b006fb1f5c9c23140dba3410ca2a6caa01fa0b3c73bb590324682289cc4ed'
LEDGER = ROOT / 'investigation/EXPERIMENTS.md'
BACKUPS = ROOT / '.local/esp-installs'


def digest(data):
    return hashlib.sha256(data).hexdigest()


def run(*args):
    return subprocess.check_output(args, stderr=subprocess.STDOUT)


def disk_info(disk):
    return plistlib.loads(run('diskutil', 'info', '-plist', disk))


def find_esp():
    tree = plistlib.loads(run('diskutil', 'list', '-plist'))
    matches = set()
    for drive in tree.get('AllDisksAndPartitions', []):
        for part in drive.get('Partitions', []):
            if part.get('DiskUUID', '').upper() == ESP_UUID:
                matches.add(part['DeviceIdentifier'])
    if len(matches) != 1:
        raise ValueError('Expected exactly one recorded Asahi ESP; it is absent or ambiguous. After a fresh UEFI installation, '
                         'supply its exact partition UUID with --esp-uuid. No partition is created by this script.')
    disk = matches.pop()
    info = disk_info(disk)
    if (info.get('DiskUUID', '').upper() != ESP_UUID or
            info.get('Content') != 'EFI' or info.get('Internal') is not True or
            info.get('FilesystemType') != 'msdos'):
        raise ValueError('Target is not the recorded internal FAT ESP')
    return disk


def early_log_uuid(source, manifest):
    entry = manifest.get('artifacts', {}).get('TOOLCHAINS.json')
    if entry is None:
        return None
    data = (source.parent/'TOOLCHAINS.json').read_bytes()
    if digest(data) != entry['sha256']:
        raise ValueError('Toolchain record differs from candidate manifest')
    log_esp = json.loads(data).get('early_log_esp')
    if not log_esp:
        return None
    target = uuid.UUID(log_esp)
    if str(target).upper() != ESP_UUID:
        raise ValueError('m1n1 early log targets a different partition UUID')
    return target


def candidate():
    manifest = verify(IMAGE)
    if (manifest.get('platform') != 'j413' or manifest.get('display') != 'physical' or
            manifest.get('debug') != 'off'):
        raise ValueError('Expected the J413 physical/debug-off image')
    early_log_uuid(IMAGE, manifest)
    data = IMAGE.read_bytes()
    if digest(data) != IMAGE_SHA256:
        raise ValueError('Build changed; this installer is pinned to the bounded USB discovery candidate')
    return data, IMAGE, manifest


def verify_internal_setup(volume, manifest):
    from tools.check_j413_setup import verify_staged_payload
    from tools.j413_setup_bundle import target_info

    binding = manifest.get('direct_setup', {})
    if binding.get('mode') != 'single-gpt-volume':
        raise ValueError('Firmware has no explicit internal Setup binding')
    target = str(uuid.UUID(binding['partition_uuid'])).upper()
    if target == ESP_UUID:
        raise ValueError('Expected a dedicated Setup volume separate from the Asahi ESP')
    target_info(volume, target, external_usb=False, internal_setup=True)
    media = json.loads((volume/'J413Setup/MEDIA.json').read_bytes())
    if media.get('mode') != 'internal-windows-setup' or media.get('partition_uuid') != target:
        raise ValueError('Internal Setup manifest does not match the firmware GPT target')
    report = verify_staged_payload(volume)
    if report['errors']:
        raise ValueError('Internal Setup media failed verification: '+str(report['errors']))
    return target


def recovery(path):
    path = path.resolve()
    if not path.is_relative_to(BACKUPS.resolve()):
        raise ValueError('Recovery record must come from this installer backup directory')
    record = json.loads(path.read_text())
    if record.get('esp_uuid') != ESP_UUID:
        raise ValueError('Recovery record belongs to a different ESP')
    source = path.parent / 'boot.bin.before'
    data = source.read_bytes()
    if digest(data) != record['backup_sha256']:
        raise ValueError('Recovery bytes do not match their recorded hash')
    return data, source, record


def source_state():
    result = {}
    for name, directory in [('root', ROOT), ('m1n1', ROOT/'m1n1_windows'), ('Mu', ROOT/'mu')]:
        result[name] = {
            'commit': run('git', '-C', str(directory), 'rev-parse', 'HEAD').decode().strip(),
            'branch': run('git', '-C', str(directory), 'branch', '--show-current').decode().strip(),
            'diff_sha256': digest(run('git', '-C', str(directory), 'diff', 'HEAD', '--binary')),
        }
    return result


def record(text):
    with LEDGER.open('a', encoding='utf-8') as stream:
        stream.write(text)
        stream.flush()
        os.fsync(stream.fileno())


def install(data, disk, source, provenance, restoring=False):
    stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')
    exp_id = 'EXP-' + stamp + '-J413-ESP-' + uuid.uuid4().hex[:8]
    directory = BACKUPS / exp_id
    directory.mkdir(parents=True, mode=0o700)
    state = source_state()
    (directory/'SOURCE.json').write_text(json.dumps(provenance, indent=2)+'\n')
    record(f'\n\n## {exp_id} — {"restore" if restoring else "install"} J413 payload\n\n'
           f'Before {datetime.now(timezone.utc).isoformat()}: target {disk}, PARTUUID {ESP_UUID}; '
           f'source {source}; SHA256 {digest(data)}; source state {json.dumps(state, sort_keys=True)}. '
           f'Command {shlex.join(sys.argv)}. Recovery destination {directory}/boot.bin.before. '
           'Expected checkpoint: verified atomic payload replacement only; no guest launch. '
           'Failure criterion: target, mount, backup, copy or hash verification fails. '
           'Evidence: this entry and backup directory; no format, repair, boot-policy change or reboot.\n')
    temporary = None
    try:
        run('diskutil', 'mount', disk)
        info = disk_info(disk)
        if info.get('DiskUUID', '').upper() != ESP_UUID:
            raise ValueError('Partition identity changed after mount')
        mount = info.get('MountPoint')
        if not mount or not Path(mount).is_dir():
            raise ValueError('ESP mount point unavailable')
        target = Path(mount)/'m1n1/boot.bin'
        if not target.is_file() or target.is_symlink():
            raise ValueError('Existing m1n1/boot.bin not found; refusing to create a new boot layout')
        old = target.read_bytes()
        backup = directory/'boot.bin.before'
        with backup.open('xb') as stream:
            stream.write(old)
            stream.flush()
            os.fsync(stream.fileno())
        backup.chmod(0o600)
        if digest(backup.read_bytes()) != digest(old):
            raise ValueError('Backup verification failed')
        metadata = directory/'RECOVERY.json'
        with metadata.open('x') as stream:
            json.dump({'esp_uuid': ESP_UUID, 'backup_sha256': digest(old),
                       'target': str(target), 'experiment': exp_id}, stream, indent=2)
            stream.write('\n')
            stream.flush()
            os.fsync(stream.fileno())
        record(f'\nBefore replacement {exp_id}: recovery {backup}, SHA256 {digest(old)}; '
               'backup verified. Existing bootability is not newly qualified; macOS startup picker remains recovery.\n')
        log_esp = None if restoring else early_log_uuid(source, provenance)
        if log_esp:
            prepare_early_log(Path(mount), log_esp)
        temporary = target.with_name('.boot.bin.new.'+uuid.uuid4().hex)
        with temporary.open('xb') as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        temporary.chmod(0o644)
        if digest(temporary.read_bytes()) != digest(data):
            raise ValueError('Temporary payload verification failed')
        os.replace(temporary, target)
        temporary = None
        run('sync')
        if digest(target.read_bytes()) != digest(data):
            raise ValueError('Installed payload verification failed')
        if log_esp:
            run('diskutil', 'unmount', disk)
        record(f'\nAfter {datetime.now(timezone.utc).isoformat()}, {exp_id}: installed '
               f'{target}, SHA256 {digest(data)}; byte verification passed. Verdict: installed; '
               'boot/USB/Windows result inconclusive. No boot phases, Windows stop/parameters, '
               'CPU/IRQ/timer or display/input/storage/SSH/RDP liveness measured; no reboot or launch. '
               'Next checkpoint: operator records this exact image boot, USB child/filesystem discovery and ARM64 selection or late failure snapshot.\n')
        print(f'Installed: {target}\nSHA256: {digest(data)}\nBackup: {backup}')
        print('Rollback: sudo python3 '+shlex.quote(str(Path(__file__).resolve()))+
              ' --esp-uuid '+shlex.quote(ESP_UUID)+' --restore '+shlex.quote(str(metadata)))
        print('No reboot performed. This remains an experimental image.')
    except Exception as exc:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
        record(f'\nAfter {datetime.now(timezone.utc).isoformat()}, {exp_id}: FAILED '
               f'{json.dumps(str(exc))}; verdict inconclusive. Backup directory {directory}; '
               'no automatic repair or reboot. Check the installed hash before any launch.\n')
        raise


def main():
    global ESP_UUID, IMAGE_SHA256
    parser = argparse.ArgumentParser(description=__doc__, epilog=
        'Recreating the UEFI environment is a separate procedure: '
        'https://asahilinux.org/docs/platform/open-os-interop/ . '
        'This experimental image has not passed a physical Windows boot.')
    parser.add_argument('--dry-run', action='store_true', help='verify artifact and target; write nothing')
    parser.add_argument('--verify-only', action='store_true', help='verify image without requiring an installed ESP')
    parser.add_argument('--image-sha256', help='expected SHA-256 of a newly recorded USB discovery build')
    parser.add_argument('--esp-uuid', help='explicit PARTUUID of a newly installed internal Asahi ESP')
    parser.add_argument('--setup-volume', type=Path, help='verify a dedicated internal Setup volume bound to the image')
    parser.add_argument('--restore', type=Path, metavar='RECOVERY.json')
    args = parser.parse_args()
    if args.setup_volume is not None and (args.restore or args.verify_only):
        parser.error('--setup-volume is for an installation or its dry run')
    if args.image_sha256:
        if args.restore or not re.fullmatch('[0-9a-fA-F]{64}', args.image_sha256):
            parser.error('--image-sha256 needs 64 hexadecimal digits and cannot be used with --restore')
        IMAGE_SHA256 = args.image_sha256.lower()
    if args.esp_uuid:
        ESP_UUID = str(uuid.UUID(args.esp_uuid)).upper()
    data, source, provenance = recovery(args.restore) if args.restore else candidate()
    if args.verify_only:
        print(f'Verified source: {source}\nSHA256: {digest(data)}')
        print('Image verification only: target and physical boot are not verified; no disk action.')
        return
    disk = find_esp()
    if args.setup_volume is not None:
        setup_target = verify_internal_setup(args.setup_volume, provenance)
        print(f'Verified internal Setup: {args.setup_volume} ({setup_target})', flush=True)
    if args.dry_run:
        print(f'Verified source: {source}\nSHA256: {digest(data)}\nTarget: {disk} ({ESP_UUID})')
        print('Dry run: no mount, backup, write, repair or reboot.')
        return
    if os.geteuid() != 0:
        raise ValueError('Run with sudo to install, or use --dry-run for read-only verification')
    install(data, disk, source, provenance, restoring=bool(args.restore))


if __name__ == '__main__':
    try:
        main()
    except (ValueError, OSError, KeyError, subprocess.CalledProcessError) as exc:
        print(f'Installation stopped: {exc}', file=sys.stderr)
        if isinstance(exc, subprocess.CalledProcessError) and exc.output:
            print(exc.output.decode(errors='replace'), file=sys.stderr)
        sys.exit(1)
