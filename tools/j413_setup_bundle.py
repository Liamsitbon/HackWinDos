#!/usr/bin/env python3
"""Stage a complete same-volume FAT32 Windows ARM64 Setup bundle, without formatting."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import plistlib
import re
import shutil
import subprocess
import sys
import tempfile
import uuid
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from tools.check_j413_setup import PATHS, inspect, verify_staged_payload
from tools.verify_install_image import verify
from tools.package_j413_drivers import audit as driver_audit


def sha(path):
    result = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(4*1024*1024), b''):
            result.update(block)
    return result.hexdigest()


def source_files(source):
    files = []
    for directory in ('efi', 'boot', 'sources', 'support'):
        parent = source/directory
        if parent.is_symlink():
            raise ValueError('Source directory symlinks are not accepted: '+directory)
        if not parent.is_dir():
            continue
        for path in sorted(parent.rglob('*')):
            relative = path.relative_to(source)
            if path.is_symlink():
                raise ValueError('Source symlinks are not accepted: '+str(relative))
            if not path.is_file() or any(part.startswith('.') for part in relative.parts):
                continue
            if re.fullmatch(r'sources/install(?:\d*\.swm|\.wim)', str(relative), re.I):
                continue
            if path.name.lower() in ('autounattend.xml', 'unattend.xml'):
                continue
            files.append(relative)
    for name in ('setup.exe', 'bootmgr.efi', 'bootmgfw.efi'):
        if (source/name).is_file():
            files.append(Path(name))
    return files


def copy_checked(source, destination, expected_sha256=None):
    if destination.exists():
        if sha(destination) != (expected_sha256 or sha(source)):
            raise ValueError('Existing file differs; refusing to replace: '+str(destination))
        return
    destination.parent.mkdir(parents=True, exist_ok=True)
    created = False
    try:
        with source.open('rb') as input_stream:
            with destination.open('xb') as output:
                created = True
                shutil.copyfileobj(input_stream, output, 4*1024*1024)
                output.flush()
                os.fsync(output.fileno())
        if sha(destination) != (expected_sha256 or sha(source)):
            raise ValueError('Copy verification failed: '+str(destination))
    except BaseException:
        if created:
            destination.unlink(missing_ok=True)
        raise


def wim(command):
    return subprocess.check_output(['wimlib-imagex', *map(str, command)], stderr=subprocess.STDOUT)


def arm64_images(path, runner=wim):
    xml = ET.fromstring(runner(['info', path, '--xml']))
    images = xml.findall('IMAGE')
    if not images or any(item.findtext('WINDOWS/ARCH') != '12' for item in images):
        raise ValueError('Every WIM image must be ARM64: '+str(path))
    return [{'index': item.get('INDEX'), 'name': item.findtext('NAME'), 'architecture': 'ARM64'} for item in images]


def stage(source, target, firmware, manifest, identity, runner=wim, include_bootstrap=True):
    identity = str(uuid.UUID(identity)).upper()
    contract = manifest.get('direct_setup', {})
    if identity != contract.get('partition_uuid') or contract.get('mode') != 'single-gpt-volume':
        raise ValueError('Firmware is bound to another Setup partition; configure and rebuild for this exact UUID')
    return stage_payload(source, target, identity, runner, firmware=firmware,
                         manifest=manifest, include_bootstrap=include_bootstrap)


def stage_payload(source, target, identity, runner=wim, *, firmware=None,
                  manifest=None, include_bootstrap=False):
    identity = str(uuid.UUID(identity)).upper()
    if (source.resolve().is_relative_to(target.resolve()) or
            target.resolve().is_relative_to(source.resolve())):
        raise ValueError('Source and destination must differ')
    if inspect(source)['errors'] or not (source/'sources/install.wim').is_file() or not (source/'setup.exe').is_file():
        raise ValueError('Source must be complete ARM64 Setup media with install.wim')
    images = {'boot.wim': arm64_images(source/'sources/boot.wim', runner),
              'install.wim': arm64_images(source/'sources/install.wim', runner)}
    files = [(source/relative, target/relative) for relative in source_files(source)
             if relative.as_posix().casefold() != PATHS[0]]
    loader = (source/PATHS[0], target/PATHS[0])
    files.append(loader)
    if include_bootstrap:
        files += [(firmware/'boot.bin', target/'m1n1/boot.bin'),
                  (firmware/'J413_EFI.fd', target/'m1n1/J413_EFI.fd')]
    # Keep the verified temporary split while exclusively copying its parts to
    # their final names. A failed split never exposes incomplete install media.
    needed = 2 * (source/'sources/install.wim').stat().st_size + 256*1024*1024
    for src, dst in files:
        if not src.is_file():
            raise ValueError('Missing source: '+str(src))
        if src.stat().st_size > 0xffffffff:
            raise ValueError('Unsplit file exceeds the FAT32 limit: '+str(src))
        if dst.exists():
            if sha(src) != sha(dst):
                raise ValueError('Existing target differs: '+str(dst))
        else:
            needed += src.stat().st_size
    if shutil.disk_usage(target).free < needed:
        raise ValueError('Insufficient space for the complete single-volume installer')
    sources = target/'sources'
    sources.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='.j413-split-', dir=sources) as staging:
        temporary = Path(staging)
        runner(['split', source/'sources/install.wim', temporary/'install.swm', '3800'])
        split = sorted(temporary.glob('install*.swm'))
        if not split or any(part.stat().st_size > 0xffffffff for part in split):
            raise ValueError('Split WIM output is absent or exceeds FAT32 limits')
        existing = {part.name for part in sources.glob('install*.swm')}
        unexpected = existing.difference(part.name for part in split)
        if unexpected:
            raise ValueError('Unexpected split WIM parts already exist: '+', '.join(sorted(unexpected)))
        for part in split:
            destination = sources/part.name
            if destination.exists() and sha(part) != sha(destination):
                raise ValueError('Existing target differs: '+str(destination))
        runner(['verify', temporary/'install.swm', '--ref='+str(temporary/'install*.swm')])
        runner(['verify', source/'sources/boot.wim'])
        for part in split:
            copy_checked(part, sources/part.name)
        for src, dst in files:
            if dst != loader[1]:
                copy_checked(src, dst)
        copy_checked(*loader)
        parts = [sources/part.name for part in split]
    result = inspect(target)
    if result['errors']:
        raise ValueError('Destination boot preflight failed: '+str(result['errors']))
    report = {
        'format_version': 1, 'created_utc': datetime.now(timezone.utc).isoformat(),
        'platform': 'j413', 'mode': 'usb-windows-setup' if firmware is None else 'same-volume-windows-setup',
        'partition_uuid': identity,
        'native_boot_qualified': False, 'images': images, 'firmware_manifest': manifest,
        'includes_bootstrap': include_bootstrap,
        'files': {str(dst.relative_to(target)): {'size': dst.stat().st_size, 'sha256': sha(dst)} for _, dst in files},
        'split_install_images': {part.name: {'size': part.stat().st_size, 'sha256': sha(part)} for part in parts},
        'source_install_wim_sha256': sha(source/'sources/install.wim'),
        'driver_status': driver_audit(ROOT/'dist/j413-driver-build'),
        'qualification': 'Files, ARM64 WIM metadata and WIM integrity verified; native boot and custom drivers unqualified',
    }
    records = target/'J413Setup'; records.mkdir(exist_ok=True)
    (records/'MEDIA.json').write_text(json.dumps(report, indent=2)+'\n')
    if firmware is not None:
        shutil.copyfile(firmware/'MANIFEST.json', records/'FIRMWARE-MANIFEST.json')
    return report


def clone_internal_media(source, target, identity, runner=wim):
    identity = str(uuid.UUID(identity)).upper()
    if (source.resolve().is_relative_to(target.resolve()) or
            target.resolve().is_relative_to(source.resolve())):
        raise ValueError('Source and destination must differ')
    checked = verify_staged_payload(source)
    if checked['errors']:
        raise ValueError('Source Setup media failed verification: '+str(checked['errors']))
    source_manifest = source/'J413Setup/MEDIA.json'
    manifest_bytes = source_manifest.read_bytes()
    media = json.loads(manifest_bytes)
    if media.get('mode') != 'usb-windows-setup' or media.get('includes_bootstrap'):
        raise ValueError('Source must be a staged standalone USB Setup volume')
    source_identity = str(uuid.UUID(media['partition_uuid'])).upper()
    if identity == source_identity:
        raise ValueError('Source and destination partition UUIDs must differ')
    files = media['files']
    if set(files) != {path.as_posix() for path in source_files(source)} or 'setup.exe' not in files:
        raise ValueError('Source files and the recorded Setup file list differ')
    parts = media['split_install_images']
    sources = target/'sources'
    if sources.exists() and any(re.fullmatch(r'install[0-9]*\.swm', path.name, re.I)
                                and path.name.lower() not in parts for path in sources.iterdir()):
        raise ValueError('Target already contains an unrelated split install image')
    records = files | {f'sources/{name}': record for name, record in parts.items()}
    needed = 0
    for name, record in records.items():
        src, dst = source/name, target/name
        if (not isinstance(record, dict) or type(record.get('size')) is not int or
                not 0 < record['size'] <= 0xffffffff or
                not re.fullmatch(r'[0-9a-f]{64}', str(record.get('sha256'))) or
                src.is_symlink() or src.stat().st_size != record['size']):
            raise ValueError('Invalid media file record: '+name)
        if not dst.resolve().is_relative_to(target.resolve()) or dst.is_symlink():
            raise ValueError('Target path escapes the Setup volume: '+name)
        if dst.exists():
            if not dst.is_file() or dst.stat().st_size != record['size'] or sha(dst) != record['sha256']:
                raise ValueError('Existing target differs: '+name)
        else:
            needed += record['size']
    if needed and shutil.disk_usage(target).free < needed + 64*1024*1024:
        raise ValueError('Insufficient FAT32 space for the recorded Setup files')

    images = {'boot.wim': arm64_images(source/'sources/boot.wim', runner),
              'install.swm': arm64_images(source/'sources/install.swm', runner)}
    report = dict(media, created_utc=datetime.now(timezone.utc).isoformat(),
                  mode='internal-windows-setup', partition_uuid=identity,
                  source_partition_uuid=source_identity,
                  source_media_sha256=hashlib.sha256(manifest_bytes).hexdigest(),
                  images=images, native_boot_qualified=False)
    metadata = target/'J413Setup/MEDIA.json'
    if not metadata.resolve().is_relative_to(target.resolve()) or metadata.is_symlink():
        raise ValueError('Target media manifest escapes the Setup volume')
    if metadata.exists():
        previous = json.loads(metadata.read_bytes())
        if any(previous.get(key) != report[key] for key in ('mode', 'partition_uuid', 'source_media_sha256')):
            raise ValueError('Existing target media manifest belongs to another source or volume')
    for name, record in records.items():
        if name != PATHS[0]:
            copy_checked(source/name, target/name, record['sha256'])
    copy_checked(source/PATHS[0], target/PATHS[0], records[PATHS[0]]['sha256'])
    if inspect(target)['errors']:
        raise ValueError('Internal Setup loader preflight failed')
    metadata.parent.mkdir(exist_ok=True)
    with tempfile.NamedTemporaryFile(mode='w', dir=metadata.parent, delete=False) as stream:
        temporary = Path(stream.name)
        try:
            json.dump(report, stream, indent=2)
            stream.write('\n')
            stream.flush()
            os.fsync(stream.fileno())
            os.replace(temporary, metadata)
        finally:
            temporary.unlink(missing_ok=True)
    return report


def target_info(volume, identity, external_usb, internal_setup=False):
    info = plistlib.loads(subprocess.check_output(['diskutil', 'info', '-plist', str(volume)]))
    if (info.get('DiskUUID', '').upper() != identity or
            info.get('FilesystemName') != 'MS-DOS FAT32' or
            not info.get('MountPoint') or Path(info['MountPoint']).resolve() != volume.resolve()):
        raise ValueError('Target UUID, FAT32 filesystem or mount point mismatch')
    if external_usb and (info.get('Internal') is not False or info.get('BusProtocol') != 'USB'):
        raise ValueError('USB Setup requires an external USB partition')
    if internal_setup and (info.get('Internal') is not True or info.get('Content') != 'Microsoft Basic Data'):
        raise ValueError('Internal Setup requires a dedicated internal Microsoft Basic Data partition')
    return info


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', type=Path, required=True)
    parser.add_argument('--volume', type=Path, required=True)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--internal-copy', action='store_true',
                      help='copy existing verified USB Setup and split WIMs to a dedicated internal FAT32 volume')
    mode.add_argument('--usb-media', action='store_true',
                        help='prepare external USB Setup for the USB-first selector')
    parser.add_argument('--partition-uuid', required=True)
    parser.add_argument('--firmware', type=Path, default=ROOT/'dist/j413/boot-experiment')
    parser.add_argument('--without-bootstrap', action='store_true', help='preserve an existing bootstrap for a later separate pinned install')
    parser.add_argument('--apply', action='store_true', help='copy files to the explicitly identified FAT volume; never format')
    args = parser.parse_args()
    identity = str(uuid.UUID(args.partition_uuid)).upper()
    target_info(args.volume, identity, args.usb_media, args.internal_copy)
    manifest = None
    if args.internal_copy:
        media = json.loads((args.source/'J413Setup/MEDIA.json').read_bytes())
        target_info(args.source, str(uuid.UUID(media['partition_uuid'])).upper(), external_usb=True)
    elif not args.usb_media:
        manifest = verify(args.firmware/'boot.bin')
        if manifest.get('direct_setup', {}).get('partition_uuid') != identity:
            raise ValueError('The candidate is bound to another volume UUID')
    if not args.apply:
        print('Target identity verified. Use --apply to stage Setup files.')
        return
    stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')
    exp = 'EXP-'+stamp+'-DIRECT-SETUP-'+uuid.uuid4().hex[:8]
    ledger = ROOT/'investigation/EXPERIMENTS.md'
    profile = 'Internal Windows Setup clone' if args.internal_copy else 'USB Windows Setup' if args.usb_media else (
        'same-volume Setup; boot.bin SHA-256 '+sha(args.firmware/'boot.bin')
        +'; manifest '+str(args.firmware/'MANIFEST.json')
    )
    record = ('\n\n## '+exp+' — Windows Setup staging\n\nBefore '+datetime.now(timezone.utc).isoformat()+
        ': target '+str(args.volume)+' PARTUUID '+identity+'; '+profile+'; command '+repr(sys.argv)+
        '. Expected checkpoint: complete verified ARM64 FAT32 Setup; no hardware launch.\n')
    with ledger.open('a') as stream: stream.write(record)
    try:
        target_info(args.volume, identity, args.usb_media, args.internal_copy)
        if args.internal_copy:
            report = clone_internal_media(args.source, args.volume, identity)
        elif args.usb_media:
            report = stage_payload(args.source, args.volume, identity)
        else:
            report = stage(args.source, args.volume, args.firmware, manifest, identity,
                           include_bootstrap=not args.without_bootstrap)
        with ledger.open('a') as stream:
            stream.write('\nAfter '+datetime.now(timezone.utc).isoformat()+', '+exp+': staged and hash/WIM verified; MEDIA.json '+str(args.volume/'J413Setup/MEDIA.json')+
                         '; verdict implemented; no native boot phases, stop code, CPU/IRQ/timer/input/storage/network liveness or reboot.\n')
        print('Same-volume Setup prepared: '+str(args.volume/'J413Setup/MEDIA.json'))
        print('Copied files: '+str(len(report['files']))+'; split install parts: '+str(len(report['split_install_images'])))
    except BaseException as error:
        with ledger.open('a') as stream: stream.write('\nAfter '+datetime.now(timezone.utc).isoformat()+', '+exp+': staging failed '+repr(error)+'; verdict inconclusive; no launch.\n')
        raise


if __name__ == '__main__':
    try:
        main()
    except (ValueError, OSError, KeyError, subprocess.CalledProcessError) as error:
        print('Setup staging stopped: '+str(error),file=sys.stderr)
        raise SystemExit(1)
