#!/usr/bin/env python3
"""List volumes and extract one file from a raw APFS container image."""

import argparse
import json
import os
from pathlib import Path
import stat
import struct
import uuid
import zlib


APFS_GPT_TYPE = uuid.UUID("7c3457ef-0000-11aa-aa11-00306543ecac").bytes_le
MAX_GPT_ENTRY_BYTES = 1024 * 1024


class ImageWindow:
    """Expose one partition to the filesystem reader as a bounded file object."""

    def __init__(self, stream, offset, size):
        self.stream = stream
        self.offset = offset
        self.size = size
        self.position = 0

    def tell(self):
        return self.position

    def seek(self, offset, whence=os.SEEK_SET):
        if whence == os.SEEK_CUR:
            offset += self.position
        elif whence == os.SEEK_END:
            offset += self.size
        elif whence != os.SEEK_SET:
            raise ValueError("invalid seek origin")
        if offset < 0:
            raise ValueError("cannot seek before the partition")
        self.position = offset
        return offset

    def read(self, size=-1):
        remaining = max(0, self.size - self.position)
        length = remaining if size < 0 else min(size, remaining)
        if length == 0:
            return b""
        self.stream.seek(self.offset + self.position)
        data = self.stream.read(length)
        self.position += len(data)
        return data


def gpt_partition(stream, size, sector_size, index):
    if index < 1:
        raise ValueError("GPT partition numbers start at 1")
    disk_sectors = size // sector_size
    stream.seek(sector_size)
    sector = stream.read(sector_size)
    if len(sector) != sector_size or sector[:8] != b"EFI PART":
        raise ValueError("GPT primary header missing for the selected sector size")
    header_size, expected_crc = struct.unpack_from("<II", sector, 12)
    if not 92 <= header_size <= sector_size:
        raise ValueError("invalid GPT header length")
    header = bytearray(sector[:header_size])
    struct.pack_into("<I", header, 16, 0)
    if zlib.crc32(header) != expected_crc:
        raise ValueError("GPT header checksum mismatch")
    current_lba, backup_lba, first_usable, last_usable = struct.unpack_from("<4Q", header, 24)
    table_lba, count, entry_size, table_crc = struct.unpack_from("<QIII", header, 72)
    table_size = count * entry_size
    if not (current_lba == 1 and 2 <= table_lba < first_usable <= last_usable
            < backup_lba < disk_sectors and 128 <= entry_size and entry_size % 128 == 0
            and 0 < table_size <= MAX_GPT_ENTRY_BYTES and index <= count
            and table_lba * sector_size + table_size <= first_usable * sector_size):
        raise ValueError("GPT table or partition number is out of bounds")
    stream.seek(table_lba * sector_size)
    entries = stream.read(table_size)
    if len(entries) != table_size or zlib.crc32(entries) != table_crc:
        raise ValueError("GPT partition table checksum mismatch")
    entry = entries[(index - 1) * entry_size:index * entry_size]
    if entry[:16] != APFS_GPT_TYPE:
        raise ValueError("selected GPT partition is not Apple APFS")
    first, last = struct.unpack_from("<QQ", entry, 32)
    if not first_usable <= first <= last <= last_usable:
        raise ValueError("APFS partition falls outside usable GPT bounds")
    return ImageWindow(stream, first * sector_size, (last + 1 - first) * sector_size)


def check_superblock(stream, size):
    header = stream.read(48)
    if len(header) != 48 or header[32:36] != b"NXSB":
        raise ValueError("expected NXSB at the container start; use --partition for a raw GPT image")
    block_size, blocks = struct.unpack_from("<IQ", header, 36)
    if block_size not in (4096, 8192, 16384, 32768, 65536):
        raise ValueError("invalid APFS container block size")
    if blocks == 0 or blocks * block_size > size:
        raise ValueError("APFS container image is incomplete")
    stream.seek(0)
    return block_size


def extract(volume, source, output):
    if not source.startswith("/") or any(
        part in {"", ".", ".."} or "\x00" in part for part in source[1:].split("/")
    ):
        raise ValueError("use an absolute path inside the APFS volume, such as /docs/file.txt")
    if volume.is_locked():
        raise ValueError("APFS volume is locked")
    entry = volume.get_file_entry_by_path(source)
    if entry is None:
        raise ValueError("APFS path not found")
    if not stat.S_ISREG(entry.get_file_mode()):
        raise ValueError("APFS path must identify a regular file")
    remaining = entry.get_size()
    with output.open("xb") as stream:
        try:
            while remaining:
                chunk = entry.read_buffer(min(remaining, 1024 * 1024))
                if not chunk or len(chunk) > remaining:
                    raise OSError("unexpected APFS file length")
                stream.write(chunk)
                remaining -= len(chunk)
            stream.flush()
        except BaseException:
            stream.close()
            output.unlink()
            raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--partition", type=int, help="1-based GPT partition number in a raw disk image")
    parser.add_argument("--sector-size", type=int, choices=(512, 4096), default=512)
    parser.add_argument("image", type=Path, help="regular raw APFS container or GPT disk image")
    action = parser.add_subparsers(dest="action", required=True)
    action.add_parser("info", help="report APFS volumes as JSON")
    copy = action.add_parser("extract", help="copy one regular file to a new destination")
    copy.add_argument("volume", type=int, help="zero-based index reported by info")
    copy.add_argument("source")
    copy.add_argument("output", type=Path)
    args = parser.parse_args()

    try:
        if not args.image.is_file():
            raise ValueError("input must be a regular image file")
        with args.image.open("rb") as stream:
            info = os.fstat(stream.fileno())
            if not stat.S_ISREG(info.st_mode):
                raise ValueError("input must be a regular image file")
            image = (ImageWindow(stream, 0, info.st_size) if args.partition is None else
                     gpt_partition(stream, info.st_size, args.sector_size, args.partition))
            block_size = check_superblock(image, image.size)
            try:
                import pyfsapfs
            except ImportError as exc:
                raise ValueError("install the libfsapfs-python binding for your Python and architecture") from exc
            container = pyfsapfs.container()
            container.open_file_object(image, "r")
            try:
                count = container.get_number_of_volumes()
                if args.action == "info":
                    volumes = []
                    for index in range(count):
                        volume = container.get_volume(index)
                        volumes.append({"index": index, "name": volume.get_name(),
                                        "uuid": volume.get_identifier(), "locked": volume.is_locked()})
                    print(json.dumps({"block_size": block_size, "volumes": volumes}, indent=2))
                elif not 0 <= args.volume < count:
                    raise ValueError("volume index is out of range")
                else:
                    extract(container.get_volume(args.volume), args.source, args.output)
            finally:
                container.close()
    except (OSError, ValueError, RuntimeError) as exc:
        parser.exit(1, f"APFS: {exc}\n")


if __name__ == "__main__":
    main()
