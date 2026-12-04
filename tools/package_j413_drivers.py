#!/usr/bin/env python3
"""Audit/package complete ARM64 binaries; INF source metadata is not a driver."""
import argparse
import hashlib
import json
from pathlib import Path
import csv
import re
import shutil
import subprocess
import sys
import tempfile

if __package__:
    from .windows_pe_arch import inspect as inspect_pe
else:
    from windows_pe_arch import inspect as inspect_pe

ROOT = Path(__file__).resolve().parents[1]
PACKAGES = {
    'AppleDockChannel': ('apple-dockchannel', 'APPL0008', 'MTP firmware, DART, IRQ and HID report adapter need qualification'),
    'AppleAgx': ('apple-agx', 'APPL0002', 'J413 runtime resource/firmware/broker contract differs from the J313 implementation'),
}
USB_SETUP_DRIVERS = ('usbxhci.sys', 'ucx01000.sys', 'usbhub3.sys', 'usbstor.sys', 'uaspstor.sys')
USB_XHCI_ID = 'PNP0D15'
GAPS = {
    'internal_audio': 'No Windows audio driver implementation in this checkout',
    'wifi': 'No Windows Wi-Fi driver implementation in this checkout',
    'bluetooth': 'No Windows Bluetooth transport driver implementation in this checkout',
    'battery_and_power': 'No completed J413 Windows ACPI/PEP runtime implementation',
    'camera': 'No Windows ISP/camera driver implementation in this checkout',
    'external_display': 'No completed Windows DCP/external-display runtime driver',
}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def arm64_native_driver(path):
    try:
        info = inspect_pe(path)
    except ValueError:
        return False
    return (info['app_abi'] == 'ARM64' and info['pe_format'] == 'PE32+' and
            info['subsystem'] == 1 and info['executable_image'])


def inf_matches_arm64(path, hardware_id):
    data = path.read_bytes()
    encoding = 'utf-16' if data.startswith((b'\xff\xfe', b'\xfe\xff')) else 'utf-8-sig'
    try:
        lines = data.decode(encoding).splitlines()
    except UnicodeError:
        return False
    sections = {}
    section = None
    for line in lines:
        line = line.partition(';')[0].strip()
        if line.startswith('[') and line.endswith(']'):
            section = line[1:-1].upper()
        elif section is not None and '=' in line:
            values = next(csv.reader([line.split('=', 1)[1]], skipinitialspace=True))
            sections.setdefault(section, []).append([value.strip().upper() for value in values])
    for model in sections.get('MANUFACTURER', []):
        if len(model) < 2:
            continue
        for decoration in model[1:]:
            if not re.fullmatch(r'NTARM64(?:\.[\d.]*)?', decoration):
                continue
            for row in sections.get(f'{model[0]}.{decoration}', []):
                if len(row) >= 2 and row[1] == 'ACPI\\' + hardware_id:
                    return True
    return False


def audit_setup_usb(wim, image):
    wim = wim.resolve(strict=True)
    command = shutil.which('wimlib-imagex')
    if command is None:
        raise ValueError('wimlib-imagex is required to inspect Setup USB drivers')

    def run(*args):
        result = subprocess.run([command, *args], capture_output=True, text=True, check=False)
        if result.returncode:
            raise ValueError(result.stderr.strip() or f'wimlib-imagex {args[0]} failed')
        return result.stdout

    drivers_dir = '/Windows/System32/drivers'
    inf_dir = '/Windows/INF'
    targets = {
        name: f'{drivers_dir}/{name}'.lower() for name in USB_SETUP_DRIVERS
    }
    targets['usbxhci.inf'] = f'{inf_dir}/usbxhci.inf'.lower()
    entries = {}
    for directory in (drivers_dir, inf_dir):
        listing = run('dir', str(wim), str(image), f'--path={directory}')
        for path in listing.splitlines():
            key = path.lower()
            if key in targets.values():
                if key in entries:
                    raise ValueError(f'Ambiguous Setup driver path: {path}')
                entries[key] = path

    results = {}
    with tempfile.TemporaryDirectory(prefix='j413-winpe-usb-') as directory:
        if entries:
            run('extract', str(wim), str(image), *entries.values(), f'--dest-dir={directory}', '--no-acls')
        for name, target in targets.items():
            source = entries.get(target)
            if source is None:
                results[name] = {'present': False}
                continue
            path = Path(directory) / Path(source).name
            results[name] = {'present': True, 'sha256': sha(path)}
            if path.suffix.lower() == '.sys':
                results[name]['native_arm64_driver'] = arm64_native_driver(path)
            else:
                results[name]['arm64_match_for_acpi_pnp0d15'] = inf_matches_arm64(path, USB_XHCI_ID)

    return {
        'image_index': image,
        'files': results,
        'usb_stack_headers_verified': all(results[name].get('native_arm64_driver') for name in USB_SETUP_DRIVERS),
        'xhci_inf_matches_acpi_pnp0d15': results['usbxhci.inf'].get('arm64_match_for_acpi_pnp0d15', False),
    }


def audit(packages_root):
    packages = {}
    for name, (source, hardware_id, limitation) in PACKAGES.items():
        files = [packages_root/name/(name+suffix) for suffix in ('.inf', '.sys', '.cat')]
        missing = [p.name for p in files if not p.is_file()]
        problems = []
        if not missing:
            if not inf_matches_arm64(files[0], hardware_id):
                problems.append('INF does not target the expected ARM64 hardware ID')
            if not arm64_native_driver(files[1]):
                problems.append('SYS is not an ARM64 PE32+ native driver')
            if files[2].stat().st_size == 0:
                problems.append('Catalog is empty')
        packages[name] = {
            'source': 'drivers/'+source+'/windows', 'hardware_id': 'ACPI\\'+hardware_id,
            'missing_files': missing, 'problems': problems,
            'complete_binary_package': not missing and not problems,
            'runtime_qualified': False, 'limitation': limitation,
            # Binary completeness is not a functioning platform/driver contract.
            # Revisit only with the source contract and a recorded experiment.
            'automatic_injection_eligible': False,
            'automatic_injection_blocker': limitation,
            'sha256': {p.name: sha(p) for p in files if p.is_file()},
        }
    return {
        'platform': 'j413', 'architecture': 'ARM64', 'runtime_qualified': False,
        'packages': packages, 'missing_native_implementations': GAPS,
        'inbox_owners': {'usb': 'USBXHCI/UCX01000/USBHUB3/USBSTOR/UASPStor/HIDUSB after valid platform handoff',
                         'storage': 'STORNVME/DISK over the emulated NVMe contract',
                         'basic_display': 'Firmware GOP/basic display; no acceleration proof'},
        'excluded': {'AppleInput': 'J313 SPI input is not the J413 DockChannel transport'},
        'all_requested_drivers_complete': False,
        'qualification': 'Binary/header audit only; catalog trust and hardware operation are not verified',
    }


def package(packages_root, output):
    report = audit(packages_root)
    selected = [n for n, item in report['packages'].items() if item['complete_binary_package']]
    if not selected:
        raise ValueError('No complete ARM64 INF/SYS/CAT package exists; INF-only files are not ready')
    if output.exists():
        raise ValueError('Output already exists; choose a new directory to preserve the previous package')
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent, prefix='.j413-driver-package-') as directory:
        staging = Path(directory)/'payload'
        staging.mkdir()
        for name in selected:
            destination = staging/name
            destination.mkdir()
            for file in report['packages'][name]['sha256']:
                shutil.copyfile(packages_root/name/file, destination/file)
                if sha(destination/file) != report['packages'][name]['sha256'][file]:
                    raise ValueError('Package changed during copy: '+name+'/'+file)
        (staging/'MANIFEST.json').write_text(json.dumps(report, indent=2)+'\n')
        shutil.copyfile(ROOT/'scripts/install-j413-drivers.ps1', staging/'install-drivers.ps1')
        shutil.copyfile(ROOT/'scripts/inject-j413-drivers.ps1', staging/'inject-drivers.ps1')
        staging.rename(output)
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--packages-root', type=Path, default=ROOT/'dist/j413-driver-build')
    parser.add_argument('--output', type=Path, default=ROOT/'dist/m2-windows-drivers')
    parser.add_argument('--audit', action='store_true', help='report gaps; do not stage drivers')
    parser.add_argument('--setup-wim', type=Path, help='inspect inbox USB driver binaries in a Setup WIM')
    parser.add_argument('--setup-image', type=int, default=2, help='WIM image index to inspect (default 2)')
    args = parser.parse_args()
    if args.setup_wim is not None and not args.audit:
        parser.error('--setup-wim requires --audit')
    if args.setup_image < 1:
        parser.error('--setup-image must be a positive index')
    try:
        report = audit(args.packages_root) if args.audit else package(args.packages_root, args.output)
        if args.setup_wim is not None:
            report['setup_usb'] = audit_setup_usb(args.setup_wim, args.setup_image)
        print(json.dumps(report, indent=2))
    except (OSError, ValueError) as error:
        print('Driver audit or packaging stopped: '+str(error), file=sys.stderr)
        raise SystemExit(1)


if __name__ == '__main__':
    main()
