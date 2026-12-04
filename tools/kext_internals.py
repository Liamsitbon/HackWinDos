#!/usr/bin/env python3
"""Report section and symbol evidence from an unwrapped macOS Boot Kernel Collection."""

import argparse
from collections import Counter
import json
import mmap
from pathlib import Path
import uuid

if __package__:
    from .analyze_kext import MachO
else:
    from analyze_kext import MachO


def image_layout(macho, offset):
    image_uuid = None
    segments = []
    sections = []
    for command, cursor, length in macho.commands(offset):
        if command == 0x1b:  # LC_UUID
            if length != 24:
                raise ValueError("invalid LC_UUID size")
            image_uuid = str(uuid.UUID(bytes=macho.data[cursor + 8:cursor + 24]))
        elif command == 0x19:  # LC_SEGMENT_64
            if length < 72:
                raise ValueError("short LC_SEGMENT_64")
            _, _, name, _, _, _, _, _, protection, count, _ = macho.unpack(
                "<II16sQQQQiiII", cursor
            )
            if length != 72 + count * 80:
                raise ValueError("invalid section count")
            segments.append(name.rstrip(b"\0").decode("ascii"))
            for index in range(count):
                section, = macho.unpack("<16s", cursor + 72 + index * 80)
                sections.append((
                    segments[-1] + "," + section.rstrip(b"\0").decode("ascii"),
                    bool(protection & 4),  # VM_PROT_EXECUTE
                ))
    return image_uuid, segments, sections


def build_report(macho, inventory):
    collection_uuid, _, _ = image_layout(macho, 0)
    entries = macho.filesets()
    loaded = set(inventory["loaded_ids"])
    manifests = {}
    for bundle in inventory["bundles"]:
        identifier = bundle.get("CFBundleIdentifier")
        if identifier:
            manifests.setdefault(identifier, []).append(bundle["path"])

    rows = []
    for identifier, entry in sorted(entries.items()):
        row = {
            "identifier": identifier,
            "loaded": identifier in loaded,
            "bundle_paths": sorted(manifests.get(identifier, [])),
        }
        try:
            image_uuid, segments, sections = image_layout(macho, entry["file_offset"])
            symbols = macho.symbols(entry["file_offset"])
            definitions = Counter(
                symbol["section"] for symbol in symbols
                if symbol["type"] & 0xee == 0x0e  # N_SECT, excluding N_STAB
            )
            if any(index < 1 or index > len(sections) for index in definitions):
                raise ValueError("symbol section outside image")
            row.update(
                uuid=image_uuid,
                segments=segments,
                sections=[name for name, _ in sections],
                named_symbols=len(symbols),
                section_definitions=sum(definitions.values()),
                executable_section_definitions=sum(
                    definitions[index] for index, (_, executable) in enumerate(sections, 1)
                    if executable
                ),
            )
        except ValueError as error:
            row["error"] = str(error)
        rows.append(row)
    return {
        "model": inventory["model"],
        "macos_build": inventory["macos_build"],
        "collection_uuid": collection_uuid,
        "fileset_ids_match": set(entries) == set(inventory["kernel_fileset_ids"]),
        "entries": rows,
    }


def render_markdown(report):
    rows = report["entries"]
    readable = [row for row in rows if "error" not in row]
    entries_with_code_names = sum(bool(row["executable_section_definitions"]) for row in readable)
    lines = [
        "# Boot Kernel Collection internals",
        "",
        f"Model `{report['model']}`, macOS build `{report['macos_build']}`, "
        f"collection UUID `{report['collection_uuid']}`.",
        "",
        "Fileset IDs match the captured macOS inventory: "
        + ("yes." if report["fileset_ids_match"] else "no. Check the source collection and inventory."),
        "",
        f"{len(rows)} embedded images, {len(readable)} parsed, "
        f"{entries_with_code_names} with named definitions in executable sections. "
        "Loaded indicates presence in the captured kernel extension list. "
        "An executable-section definition may be a label or thunk. Missing names do not imply missing code.",
        "",
        "[Component catalog](README.md) · [USB and hardware stacks](HARDWARE-STACKS.md)",
        "",
        "| Embedded image | Loaded | Manifests | Segments | Sections | Named symbols | Section definitions | Executable-section definitions |",
        "| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for row in rows:
        prefix = f"| `{row['identifier']}` | {'yes' if row['loaded'] else '—'} | {len(row['bundle_paths'])} |"
        if "error" in row:
            lines.append(prefix + f" {row['error']} | — | — | — | — |")
            continue
        lines.append(
            prefix + f" {len(row['segments'])} | {len(row['sections'])} | {row['named_symbols']} |"
            f" {row['section_definitions']} | {row['executable_section_definitions']} |"
        )
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("collection", type=Path)
    parser.add_argument("inventory", type=Path)
    parser.add_argument("markdown", type=Path)
    parser.add_argument("--json", type=Path, help="write section names and bundle paths to a local report")
    args = parser.parse_args()
    try:
        inventory = json.loads(args.inventory.read_text())
        with args.collection.open("rb") as stream:
            with mmap.mmap(stream.fileno(), 0, access=mmap.ACCESS_READ) as data:
                report = build_report(MachO(data), inventory)
        args.markdown.write_text(render_markdown(report))
        if args.json:
            args.json.write_text(json.dumps(report, indent=2) + "\n")
    except (OSError, ValueError, KeyError) as error:
        parser.exit(1, f"{error}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
