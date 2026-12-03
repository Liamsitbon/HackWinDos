#!/usr/bin/env python3
"""Inspect a Windows PE image's architecture and role without loading it."""

import argparse
import json
from pathlib import Path
import struct

ARCHITECTURES = {
    0x014C: "x86",
    0x8664: "x64",
    0xAA64: "ARM64",
    0xA641: "ARM64EC",
    0xA64E: "ARM64X",
}


def inspect(path):
    with path.open("rb") as stream:
        dos = stream.read(64)
        if len(dos) != 64 or dos[:2] != b"MZ":
            raise ValueError("missing DOS header")
        offset, = struct.unpack_from("<I", dos, 60)
        length = stream.seek(0, 2)
        if offset < 64 or offset > length - 24:
            raise ValueError("invalid PE header offset")
        stream.seek(offset)
        header = stream.read(24)
        if header[:4] != b"PE\0\0":
            raise ValueError("missing PE signature")
        machine, = struct.unpack_from("<H", header, 4)
        optional_size, flags = struct.unpack_from("<HH", header, 20)
        if optional_size < 70 or optional_size > length - offset - 24:
            raise ValueError("invalid optional header length")
        optional = stream.read(70)
        magic, = struct.unpack_from("<H", optional)
        subsystem, = struct.unpack_from("<H", optional, 68)
        if magic not in {0x010B, 0x020B}:
            raise ValueError("unsupported optional header type")
    name = ARCHITECTURES.get(machine, f"unknown (0x{machine:04x})")
    if subsystem in (10, 11, 12, 13):
        role, expectation = "efi", "requires compatible firmware and EFI image type"
    elif path.suffix.lower() == ".sys":
        role = "driver-candidate"
        expectation = ("native ARM64 PE header" if machine == 0xAA64 and magic == 0x020B and subsystem == 1
                       else "does not meet the ARM64 native driver header requirement")
    elif flags & 0x2000:
        role, expectation = "dll", "must match the loading process and its supported ABI"
    elif subsystem in (2, 3) and machine in (0x014C, 0x8664):
        role, expectation = "windows-app", "candidate for Windows 11 on Arm user-mode emulation"
    else:
        role, expectation = "other", "review the executable and its dependencies"
    return {
        "path": str(path), "machine": name, "subsystem": subsystem,
        "pe_format": "PE32+" if magic == 0x020B else "PE32",
        "executable_image": bool(flags & 0x0002),
        "role": role, "windows_arm64_expectation": expectation,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="+", type=Path)
    args = parser.parse_args()
    results = []
    failed = False
    for path in args.file:
        try:
            results.append(inspect(path))
        except (OSError, ValueError) as exc:
            results.append({"path": str(path), "error": str(exc)})
            failed = True
    print(json.dumps(results, indent=2))
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
