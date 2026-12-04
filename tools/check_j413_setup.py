#!/usr/bin/env python3
"""Read-only structural preflight; not firmware, BCD or Windows runtime proof."""
from pathlib import Path
import argparse
import hashlib
import json
import re
import struct

PATHS = ('efi/boot/bootaa64.efi', 'efi/microsoft/boot/bcd', 'sources/boot.wim', 'boot/boot.sdi')


def inspect(volume):
    root = Path(volume)
    result = {'files': {}, 'errors': [], 'qualification': 'headers-only-no-runtime-proof'}
    for rel in PATHS:
        p = root / rel
        try:
            size = p.stat().st_size
            with p.open('rb') as f:
                header = f.read(4096)
                if rel.endswith('.efi'):
                    if len(header) < 64 or header[:2] != b'MZ':
                        raise ValueError('missing DOS header')
                    offset = struct.unpack_from('<I', header, 60)[0]
                    if offset < 64 or offset > size - 94:
                        raise ValueError('PE header outside file')
                    f.seek(offset)
                    pe = f.read(94)
                    if pe[:4] != b'PE\0\0' or struct.unpack_from('<H', pe, 4)[0] != 0xaa64:
                        raise ValueError('loader is not ARM64 PE')
                    if struct.unpack_from('<H', pe, 24)[0] != 0x20b or struct.unpack_from('<H', pe, 92)[0] != 10:
                        raise ValueError('loader is not a PE32+ EFI application')
                elif rel.endswith('/bcd'):
                    if size < 4096 or header[:4] != b'regf':
                        raise ValueError('BCD registry hive header absent/truncated')
                elif rel.endswith('boot.wim'):
                    if len(header) < 12 or header[:8] != b'MSWIM\0\0\0':
                        raise ValueError('WIM header absent')
                    length = struct.unpack_from('<I', header, 8)[0]
                    if length < 208 or length > size:
                        raise ValueError('WIM declared header outside file')
                elif size < 512 or header[:8] != b'$SDI0001':
                    raise ValueError('SDI header absent/truncated')
            result['files'][rel] = {'size': size, 'header_valid': True}
        except (OSError, ValueError, struct.error) as error:
            result['errors'].append(f'{rel}: {error}')
    return result


def verify_staged_payload(volume):
    """Audit the boot files and all split installer payloads against MEDIA.json."""
    root = Path(volume).resolve()
    result = inspect(root)
    result['qualification'] = 'headers-and-manifest-bytes-no-runtime-proof'
    result['verified_payload'] = {}
    manifest = root / 'J413Setup' / 'MEDIA.json'
    try:
        if not manifest.resolve(strict=True).is_relative_to(root):
            raise ValueError('manifest escapes volume')
        media = json.loads(manifest.read_bytes())
        if not isinstance(media, dict) or media.get('platform') != 'j413' or media.get('format_version') != 1:
            raise ValueError('unsupported J413 media manifest')
        files = media.get('files')
        parts = media.get('split_install_images')
        if not isinstance(files, dict) or not isinstance(parts, dict):
            raise ValueError('missing file or split image manifest')
        if len(parts) > 99 or any(not re.fullmatch(r'install(?:[2-9]|[1-9][0-9])?\.swm', name)
                                  for name in parts):
            raise ValueError('invalid split image filenames')
        expected = ['install.swm', *(f'install{i}.swm' for i in range(2, len(parts) + 1))]
        if set(parts) != set(expected):
            raise ValueError('missing first or non-contiguous split image')
        actual = {path.name.lower() for path in (root / 'sources').iterdir()
                  if re.fullmatch(r'install[0-9]*\.swm', path.name, flags=re.IGNORECASE)}
        if actual != set(expected):
            raise ValueError('on-disk split image set differs from manifest')
    except (OSError, ValueError) as error:
        result['errors'].append(f'J413Setup/MEDIA.json: {error}')
        return result

    records = {name: files.get(name) for name in PATHS}
    records.update({f'sources/{name}': parts[name] for name in expected})
    for name, record in records.items():
        path = root / name
        try:
            if (not isinstance(record, dict) or type(record.get('size')) is not int or
                    record['size'] <= 0 or not isinstance(record.get('sha256'), str) or
                    not re.fullmatch(r'[0-9a-f]{64}', record['sha256'])):
                raise ValueError('missing or invalid size/hash record')
            if not path.resolve(strict=True).is_relative_to(root) or not path.is_file():
                raise ValueError('expected a regular file inside the Setup volume')
            with path.open('rb') as source:
                size = source.seek(0, 2)
                if size != record['size']:
                    raise ValueError('size differs from the manifest')
                source.seek(0)
                sha256 = hashlib.sha256()
                for block in iter(lambda: source.read(1024 * 1024), b''):
                    sha256.update(block)
                digest = sha256.hexdigest()
            if digest != record['sha256']:
                raise ValueError('SHA-256 differs from the manifest')
            result['verified_payload'][name] = {'size': size, 'sha256': digest}
        except (OSError, ValueError) as error:
            result['errors'].append(f'{name}: {error}')
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('volume', type=Path)
    parser.add_argument('--verify-payload', action='store_true',
                        help='verify boot files and split install images against MEDIA.json')
    args = parser.parse_args()
    report = verify_staged_payload(args.volume) if args.verify_payload else inspect(args.volume)
    print(json.dumps(report, indent=2))
    raise SystemExit(bool(report['errors']))
