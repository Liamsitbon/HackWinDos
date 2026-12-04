#!/usr/bin/env python3
"""Inspect a Windows PE image's architecture and role without loading it."""

import argparse
import json
from pathlib import Path
import struct

LOAD_CONFIG_DIRECTORY = 10
# directory start, load-config CHPE pointer, image base, pointer type
HYBRID_FIELDS = {
    0x014C: (96, 124, 28, "<I", "CHPE x86"),
    0x8664: (112, 200, 24, "<Q", "ARM64EC"),
    0xAA64: (112, 200, 24, "<Q", "ARM64X"),
}

ARCHITECTURES = {
    0x014C: "x86",
    0x8664: "x64",
    0xAA64: "ARM64",
    0xA641: "ARM64EC",
    0xA64E: "ARM64X",
}


def hybrid_abi(stream, length, machine, optional, section_count):
    """Recognize file-backed CHPE metadata in x86, AMD64 and ARM64 images."""
    if machine not in HYBRID_FIELDS:
        return None
    directories, chpe_offset, image_base_offset, pointer_format, abi = HYBRID_FIELDS[machine]
    directory = directories + LOAD_CONFIG_DIRECTORY * 8
    if len(optional) < directory + 8:
        return None
    directory_count, = struct.unpack_from("<I", optional, directories - 4)
    if directory_count <= LOAD_CONFIG_DIRECTORY:
        return None
    config_rva, config_size = struct.unpack_from("<II", optional, directory)
    config_prefix_size = chpe_offset + struct.calcsize(pointer_format)
    if not config_rva or config_size < config_prefix_size:
        return None
    if not 1 <= section_count <= 96:
        raise ValueError("invalid PE section count for load configuration")
    sections = stream.read(section_count * 40)
    if len(sections) != section_count * 40:
        raise ValueError("truncated PE section table")

    def read_rva(rva, size):
        matches = []
        for start in range(0, len(sections), 40):
            virtual_size, base, raw_size, raw_base = struct.unpack_from("<IIII", sections, start + 8)
            offset = rva - base
            if 0 <= offset and offset + size <= min(virtual_size or raw_size, raw_size):
                matches.append(raw_base + offset)
        if len(matches) != 1 or not 0 < matches[0] <= length - size:
            raise ValueError("PE load-config or CHPE metadata RVA is not uniquely file-backed")
        stream.seek(matches[0])
        data = stream.read(size)
        if len(data) != size:
            raise ValueError("truncated PE metadata")
        return data

    config = read_rva(config_rva, config_prefix_size)
    version_size, = struct.unpack_from("<I", config)
    if version_size < config_prefix_size:
        return None
    metadata_va, = struct.unpack_from(pointer_format, config, chpe_offset)
    if not metadata_va:
        return None
    image_base, = struct.unpack_from(pointer_format, optional, image_base_offset)
    metadata_rva = metadata_va - image_base
    if not 0 < metadata_rva <= 0xffffffff:
        raise ValueError("invalid CHPE metadata virtual address")
    version, = struct.unpack("<I", read_rva(metadata_rva, 4))
    if not version:
        raise ValueError("invalid CHPE metadata version")
    return abi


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
        machine, section_count = struct.unpack_from("<HH", header, 4)
        optional_size, flags = struct.unpack_from("<HH", header, 20)
        if optional_size < 70 or optional_size > length - offset - 24:
            raise ValueError("invalid optional header length")
        optional = stream.read(optional_size)
        if len(optional) != optional_size:
            raise ValueError("truncated PE optional header")
        magic, = struct.unpack_from("<H", optional)
        subsystem, = struct.unpack_from("<H", optional, 68)
        if magic not in {0x010B, 0x020B}:
            raise ValueError("unsupported optional header type")
        if ((machine == 0x014C and magic != 0x010B) or
                (machine in (0x8664, 0xAA64, 0xA641, 0xA64E) and magic != 0x020B)):
            raise ValueError("COFF machine and optional-header format disagree")
        hybrid = hybrid_abi(stream, length, machine, optional, section_count)
    name = ARCHITECTURES.get(machine, f"unknown (0x{machine:04x})")
    abi = hybrid or name
    if subsystem in (10, 11, 12, 13):
        role, expectation = "efi", "requires compatible firmware and EFI image type"
    elif path.suffix.lower() == ".sys":
        role = "driver-candidate"
        expectation = ("native ARM64 PE header" if abi == "ARM64" and magic == 0x020B and subsystem == 1
                       else "does not meet the ARM64 native driver header requirement")
    elif flags & 0x2000:
        role, expectation = "dll", "must match the loading process and its supported ABI"
    elif subsystem in (2, 3) and abi in {*ARCHITECTURES.values(), "CHPE x86"}:
        role = "windows-app"
        expectation = {
            "x86": "x86 user-mode emulation with WOW64",
            "CHPE x86": "x86-compatible hybrid image for Windows on ARM64",
            "x64": "x64 user-mode emulation with Prism on Windows 11 24H2 and later",
            "ARM64": "native ARM64 Windows application",
            "ARM64EC": "native ARM64EC code can interoperate with emulated x64 modules",
            "ARM64X": "hybrid image with ARM64 and x64/ARM64EC loader views",
        }[abi]
    else:
        role, expectation = "other", "review the executable and its dependencies"
    return {
        "path": str(path), "machine": name, "app_abi": abi,
        "chpe_metadata_present": hybrid is not None, "subsystem": subsystem,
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
