#!/usr/bin/env python3
"""Inventory macOS driver metadata and live identities without copying binaries."""

import argparse
from collections import Counter
import json
import os
from pathlib import Path
import plistlib
import re
import subprocess
from xml.parsers.expat import ExpatError

IDENTIFIER = r"[A-Za-z0-9_-]+(?:\.[A-Za-z0-9_-]+)+"
FILESET = re.compile(r"^\[macho\] cmd .*'LC_FILESET_ENTRY'.* entry:(" + IDENTIFIER + r")\s*$")
LOADED = re.compile(r"^\s*\d+\s+\d+\s+\S+\s+\S+\s+\S+\s+(" + IDENTIFIER + r")\s+\(")
CLASSES = re.compile(r"<class ([A-Za-z_][A-Za-z0-9_:]*),")

ROOTS = (
    "/System/KernelKit",
    "/System/Library/ExtensionKit",
    "/System/Library/Extensions",
    "/Library/Extensions",
    "/System/Library/DriverExtensions",
    "/Library/DriverExtensions",
    "/System/Library/SystemExtensions",
    "/Library/SystemExtensions",
    "/System/Library/Filesystems",
    "/Library/Filesystems",
)
SUFFIXES = {".kext", ".dext", ".systemextension", ".fs", ".appex", ".sysexpt"}


def read_plist(path):
    try:
        with path.open("rb") as stream:
            return plistlib.load(stream)
    except ExpatError:
        return plistlib.loads(subprocess.check_output(
            ["/usr/bin/plutil", "-convert", "binary1", "-o", "-", "--", str(path)],
            stderr=subprocess.PIPE, timeout=15,
        ))


def probe(command, pattern, errors):
    try:
        output = subprocess.check_output(command, text=True, stderr=subprocess.PIPE, timeout=120)
    except (OSError, subprocess.SubprocessError) as exc:
        errors.append({"probe": " ".join(command), "error": type(exc).__name__})
        return None
    matches = [m.group(1) for line in output.splitlines() if (m := pattern.search(line))]
    if not matches:
        errors.append({"probe": " ".join(command), "error": "no matching records"})
        return None
    return Counter(matches)


def bundle(path, live_classes):
    record = {"path": str(path), "kind": path.suffix[1:]}
    try:
        for relative in ("Contents/Info.plist", "Info.plist", "Resources/Info.plist"):
            try:
                metadata = read_plist(path / relative)
                record["plist"] = relative
                break
            except FileNotFoundError:
                continue
        else:
            raise FileNotFoundError("no bundle manifest")
        if not isinstance(metadata, dict):
            raise ValueError("plist root is not a dictionary")
    except (OSError, ValueError, ExpatError, plistlib.InvalidFileException,
            subprocess.SubprocessError) as exc:
        record["metadata_error"] = type(exc).__name__
        return record

    for key in ("CFBundleIdentifier", "CFBundleVersion", "CFBundleExecutable"):
        value = metadata.get(key)
        if isinstance(value, str):
            record[key] = value
    for key in ("EXAppExtensionAttributes", "NSExtension"):
        fields = metadata.get(key)
        if isinstance(fields, dict):
            record[key] = {
                field: fields[field] for field in (
                    "EXExtensionPointIdentifier", "NSExtensionPointIdentifier",
                    "NSExtensionPrincipalClass",
                ) if isinstance(fields.get(field), str)
            }
    deps = metadata.get("OSBundleLibraries", {})
    record["dependencies"] = sorted(deps) if isinstance(deps, dict) else []
    personalities = metadata.get("IOKitPersonalities", {})
    record["personalities"] = []
    if isinstance(personalities, dict):
        for name, fields in sorted(personalities.items()):
            if not isinstance(fields, dict):
                continue
            entry = {"name": name}
            for key in ("IOClass", "IOProviderClass", "IOUserClass", "IONameMatch",
                        "IOPCIPrimaryMatch", "IOPCIClassMatch", "IOPropertyMatch"):
                value = fields.get(key)
                if isinstance(value, str) or (
                    isinstance(value, list) and all(isinstance(item, str) for item in value)
                ):
                    entry[key] = value
                elif key == "IOPropertyMatch" and isinstance(value, dict):
                    entry["IOPropertyMatchKeys"] = sorted(value)
            if live_classes is not None:
                entry["observed_classes"] = sorted(
                    {entry[key] for key in ("IOClass", "IOUserClass")
                     if isinstance(entry.get(key), str) and entry[key] in live_classes}
                )
            record["personalities"].append(entry)
    return record


def extension_point(path):
    record = {"path": str(path), "kind": "appexpt"}
    try:
        data = read_plist(path)
        if not isinstance(data, dict):
            raise ValueError("extension point plist root is not a dictionary")
    except (OSError, ValueError, ExpatError, plistlib.InvalidFileException,
            subprocess.SubprocessError) as exc:
        record["metadata_error"] = type(exc).__name__
        return record
    record["extension_points"] = {
        name: {
            key: attrs[key] for key in (
                "EXConnectionHandlerClass", "EXExtensionPointIsPublic",
                "EXPresentsUserInterface", "EXSupportedPlatforms",
            ) if key in attrs
        }
        for name, attrs in data.items() if isinstance(attrs, dict)
    }
    return record


def capture():
    errors = []
    loaded = probe(["/usr/bin/kmutil", "showloaded", "--list-only"], LOADED, errors)
    fileset = probe(["/usr/bin/kmutil", "inspect", "--show-fileset-entries", "-M", "-z"],
                    FILESET, errors)
    classes = probe(["/usr/sbin/ioreg", "-p", "IOService", "-w", "0"], CLASSES, errors)
    records = []
    roots = []

    def walk_error(exc):
        errors.append({"path": exc.filename, "error": type(exc).__name__})

    for root_name in ROOTS:
        root = Path(root_name)
        if not root.is_dir():
            roots.append({"path": root_name, "status": "unavailable"})
            continue
        roots.append({"path": root_name, "status": "scanned"})
        for directory, dirs, files in os.walk(root, onerror=walk_error):
            for name in sorted(dirs):
                path = Path(directory) / name
                if not path.is_symlink() and path.suffix in SUFFIXES:
                    records.append(bundle(path, classes))
            if root_name == "/System/Library/ExtensionKit":
                for name in files:
                    path = Path(directory) / name
                    if path.suffix == ".appexpt" and not path.is_symlink():
                        records.append(extension_point(path))

    bundle_ids = {entry.get("CFBundleIdentifier") for entry in records}
    for entry in records:
        identifier = entry.get("CFBundleIdentifier")
        entry["loaded"] = identifier in loaded if loaded is not None and identifier else None
        entry["kernel_fileset"] = identifier in fileset if fileset is not None and identifier else None

    return {
        "schema_version": 1,
        "model": subprocess.check_output(["/usr/sbin/sysctl", "-n", "hw.model"], text=True).strip(),
        "macos_build": subprocess.check_output(["/usr/bin/sw_vers", "-buildVersion"], text=True).strip(),
        "roots": roots,
        "bundles": sorted(records, key=lambda row: row["path"]),
        "loaded_ids": sorted(loaded) if loaded is not None else None,
        "kernel_fileset_ids": sorted(fileset) if fileset is not None else None,
        "loaded_without_bundle": sorted(set(loaded) - bundle_ids) if loaded is not None else None,
        "fileset_without_bundle": sorted(set(fileset) - bundle_ids) if fileset is not None else None,
        "io_service_class_counts": dict(sorted(classes.items())) if classes is not None else None,
        "errors": errors,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="new JSON file, recommended under .local")
    args = parser.parse_args()
    report = capture()
    with args.output.open("x", encoding="utf-8") as stream:
        json.dump(report, stream, indent=2, ensure_ascii=False)
        stream.write("\n")


if __name__ == "__main__":
    main()
