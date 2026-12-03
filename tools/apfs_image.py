#!/usr/bin/env python3
"""List volumes and extract one file from a raw APFS container image."""

import argparse
import json
import os
from pathlib import Path
import stat
import struct


def check_superblock(stream):
    header = stream.read(48)
    if len(header) != 48 or header[32:36] != b"NXSB":
        raise ValueError("expected an APFS container image starting at NXSB (not GPT, DMG or sparseimage)")
    block_size, blocks = struct.unpack_from("<IQ", header, 36)
    if block_size not in (4096, 8192, 16384, 32768, 65536):
        raise ValueError("invalid APFS container block size")
    if blocks == 0 or blocks * block_size > os.fstat(stream.fileno()).st_size:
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
    parser.add_argument("image", type=Path, help="regular file containing the raw APFS partition")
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
            if not stat.S_ISREG(os.fstat(stream.fileno()).st_mode):
                raise ValueError("input must be a regular image file")
            block_size = check_superblock(stream)
            try:
                import pyfsapfs
            except ImportError as exc:
                raise ValueError("install the libfsapfs-python binding for your Python and architecture") from exc
            container = pyfsapfs.container()
            container.open_file_object(stream, "r")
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
