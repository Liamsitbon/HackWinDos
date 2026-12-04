"""Record format and macOS setup for the two opt-in J413 m1n1 log files."""

import argparse
from pathlib import Path
import os
import plistlib
import stat
import struct
import subprocess
from uuid import UUID
import zlib

BLOCK = 4096
HEADER = 24
MAGIC = b'J413M1L1'
SLOTS = ('J413M0.LOG', 'J413M1.LOG')


def new_record(role):
    data = bytearray(BLOCK)
    data[:8] = MAGIC
    data[8] = role
    struct.pack_into('<I', data, BLOCK - 4, zlib.crc32(data[:-4]))
    return bytes(data)


def decode_record(data, role):
    if len(data) != BLOCK or data[:8] != MAGIC or data[8] != role:
        raise ValueError('wrong m1n1 log format or role')
    if zlib.crc32(data[:-4]) != struct.unpack_from('<I', data, BLOCK - 4)[0]:
        raise ValueError('m1n1 log CRC mismatch')
    checkpoint, length = struct.unpack_from('<BH', data, 9)
    ticks, = struct.unpack_from('<Q', data, 16)
    if checkpoint > 3 or length > BLOCK - HEADER - 4:
        raise ValueError('invalid m1n1 checkpoint or length')
    if not checkpoint:
        return b'Slot prepared, no m1n1 checkpoint saved.\n'
    label = {
        1: 'initialization complete',
        2: 'chainload prepared' if role == 0 else 'before hypervisor initialization',
        3: 'boot stopped',
    }[checkpoint]
    payload = data[HEADER:HEADER + length]
    # Keep readable console output and strip control codes before displaying it.
    payload = bytes(c if c in (9, 10, 13) or 32 <= c < 127 else 63 for c in payload)
    return f'{label} (counter {ticks})\n'.encode() + payload


def prepare(mount, expected_uuid):
    info = plistlib.loads(subprocess.check_output(
        ['diskutil', 'info', '-plist', str(mount)], stderr=subprocess.STDOUT))
    if (info.get('MountPoint') != str(mount) or info.get('Internal') is not True or
            info.get('Content') != 'EFI' or info.get('FilesystemType') != 'msdos' or
            info.get('DeviceBlockSize') != BLOCK or
            info.get('DiskUUID', '').upper() != str(expected_uuid).upper()):
        raise ValueError('expected the mounted internal 4 KiB FAT ESP for that partition UUID')

    directory = mount / 'm1n1'
    bootstrap = directory / 'boot.bin'
    if directory.is_symlink() or not bootstrap.is_file() or bootstrap.is_symlink():
        raise ValueError('m1n1/boot.bin anchor missing')
    for role, name in enumerate(SLOTS):
        path = directory / name
        try:
            with path.open('xb') as stream:
                stream.write(new_record(role))
                stream.flush()
                os.fsync(stream.fileno())
        except FileExistsError:
            if not stat.S_ISREG(path.lstat().st_mode) or path.stat().st_size != BLOCK:
                raise ValueError(f'invalid existing slot {path}')
            decode_record(path.read_bytes(), role)
        print(path)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--prepare-mount', type=Path, required=True)
    parser.add_argument('--esp-uuid', type=UUID, required=True)
    args = parser.parse_args()
    try:
        prepare(args.prepare_mount.resolve(strict=True), args.esp_uuid)
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        parser.exit(2, f'm1n1 log slots unavailable: {error}\n')
