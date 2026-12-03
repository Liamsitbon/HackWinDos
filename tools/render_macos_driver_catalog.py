#!/usr/bin/env python3
"""Render one evidence sheet per system component from a macOS inventory."""

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re

FAMILIES = (
    ("P0", "boot-usb", r"xhci|dwc3|usbhost|usbmassstorage|usbtypec|usbpci|usbbus"),
    ("P0", "boot-storage", r"nvme|appleans|ioblockstorage|applenvme|iostorage"),
    ("P0", "platform", r"t8112|t8110dart|iodartfamily|appleaic|applepmgr|iommu|appleinterrupt"),
    ("P1", "input", r"dockchannel|hidtransport|hidkeyboard|multitouch|appleuserhiddrivers"),
    ("P1", "display-gpu", r"agxg14g|g14grtbuddy|iogpufamily|iographicsfamily|appledcp"),
    ("P1", "firmware-transport", r"rtbuddy|appleasc|applemailbox"),
    ("P2", "filesystems", r"filesystems|apfs|fskit|exfat"),
    ("P2", "power-thermal", r"battery|applesmc|thermal|appleclpc|applepmu"),
    ("P2", "network-radio", r"bcmwlan|ioskywalk|wifi|bluetooth|80211|ethernet|centauri"),
    ("P2", "audio", r"aopaudio|aop2|audiofamily|applemca|applecs42|appletas|appleaudio"),
    ("P3", "media-accessories", r"camera|appleisp|gamepad|appleave|appleavd|thunderbolt|backlight|appleane"),
    ("P3", "security-hardware", r"sepmanager|touchid|biometric|applecredential"),
)
LABELS = {
    "P0": "Windows boot and platform contracts",
    "P1": "Built-in input, graphics and coprocessor transport",
    "P2": "Filesystem access and daily-use hardware",
    "P3": "Additional hardware to investigate",
    "P4": "Apple runtime, app components and alternatives without J413 evidence",
    "PU": "Unclassified, pending evidence",
}
CONTRACTS = {
    "boot-usb": "UEFI xHCI and storage discovery first. Windows inbox xHCI, hub, storage and HID require a compatible runtime handoff.",
    "boot-storage": "Confirm which controller is visible to WinPE and which layer owns ANS queues, DMA and reset. Check the existing NVMe bridge before considering Storport work.",
    "platform": "Verify the J413 ADT, m1n1 handoff and Mu ACPI resources. Establish DMA, IRQ and power ownership at the platform layer.",
    "input": "Confirm the DockChannel/MTP resources and startup sequence, parse real HID descriptors, then publish verified keyboard and touchpad reports through VHF.",
    "display-gpu": "Qualify DCP scanout separately from G14G rendering. WDDM needs the matching firmware, UAT mappings, queues/fences and user-mode driver.",
    "firmware-transport": "Identify the coprocessor endpoint and firmware version, mailbox lifecycle, address translation and bounded recovery before enabling any client.",
    "filesystems": "Identify the filesystem or helper role. For APFS image access, start with the repository's read-only userspace tool.",
    "power-thermal": "Confirm SMC and PMGR ownership, thermal limits and allowed battery telemetry. Qualify read-only status before power state changes.",
    "network-radio": "Verify the attached device and firmware before choosing WiFiCx, NDIS/NetAdapterCx or Bluetooth HCI.",
    "audio": "Verify AOP, MCA, codec and amp transport. Separate capture, headphones and speakers. Speaker playback requires hardware protection.",
    "media-accessories": "Identify the service/provider and hardware transport before selecting an inbox driver or device-specific runtime model.",
    "security-hardware": "Document public interfaces and device roles. Preserve SEP authentication and key-management boundaries.",
    "macos-runtime": "This is an Apple runtime or extension host component. Any equivalent Windows feature belongs to its corresponding Windows API or service.",
    "unqualified-variant": "Confirm board, chip and provider before assigning this inactive variant to the J413 hardware path.",
    "unknown": "Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.",
}


def classify(record):
    path = record["path"]
    identifier = record.get("CFBundleIdentifier", "")
    if (path.startswith("/System/KernelKit/") or record["kind"] in {"appex", "appexpt", "sysexpt"}
            or identifier.startswith(("com.apple.kpi.", "com.apple.kec."))
            or identifier == "com.apple.kernel"):
        return "P4", "macos-runtime"
    evidence = identifier + " " + Path(path).name
    for rank, family, pattern in FAMILIES:
        if re.search(pattern, evidence, re.IGNORECASE):
            if record["kind"] == "kext" and not record.get("loaded") and not record.get("kernel_fileset"):
                return "P4", "unqualified-variant"
            return rank, family
    return "PU", "unknown"


def observed(flag):
    return "yes" if flag is True else "no" if flag is False else "unknown / not applicable"


def page(record, rank, family, report):
    name = Path(record["path"]).name
    lines = [
        f"# {name}", "", f"Priority **{rank}** · {LABELS[rank]}.", "",
        f"Family **{family}**. This is a research ranking for J413, not proof of a device binding.",
        "", f"Measured on `{report['model']}`, macOS build `{report['macos_build']}`.", "",
        "## Local evidence", "", f"- Path: `{record['path']}`.",
        f"- Component kind: `{record['kind']}`.",
        f"- Bundle identifier: `{record.get('CFBundleIdentifier', 'unavailable')}`.",
        f"- Version: `{record.get('CFBundleVersion', 'unavailable')}`.",
        f"- Declared executable: `{record.get('CFBundleExecutable', 'unavailable')}`.",
        f"- Loaded kernel ID: {observed(record.get('loaded'))}.",
        f"- Kernel fileset entry: {observed(record.get('kernel_fileset'))}.",
    ]
    if "metadata_error" in record:
        lines.append(f"- Manifest read status: `{record['metadata_error']}`.")
    if "plist" in record:
        lines.append(f"- Bundle manifest: `{record['plist']}`.")
    lines.extend(["", "## Dependencies and matching", ""])
    dependencies = record.get("dependencies", [])
    if dependencies:
        lines.extend(f"- Declared kernel dependency `{dep}`." for dep in dependencies)
    else:
        lines.append("No kernel dependency listed in the collected metadata.")
    for entry in record.get("personalities", []):
        lines.extend(["", f"### {entry['name'].strip()}", ""])
        for key, value in entry.items():
            if key != "name":
                lines.append(f"- `{key}` — `{json.dumps(value, ensure_ascii=False)}`")
    for key in ("EXAppExtensionAttributes", "NSExtension", "extension_points"):
        if record.get(key):
            lines.extend(["", f"`{key}`", "", "```json",
                          json.dumps(record[key], indent=2, ensure_ascii=False), "```"])
    lines.extend([
        "", "## Windows boundary", "", CONTRACTS[family], "",
        "The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,",
        "register semantics and Windows runtime behavior require separate evidence.",
        "An observed IOKit class name is a correlation and may match several bundles.", "",
        "[Platform research and source references](../PLATFORM.md)", "",
    ])
    return "\n".join(lines)


def render(report, destination):
    records = list(report["bundles"])
    loaded = set(report["loaded_ids"] or [])
    fileset = set(report["kernel_fileset_ids"] or [])
    for identifier in sorted(set(report["loaded_without_bundle"] or []) |
                             set(report["fileset_without_bundle"] or [])):
        records.append({
            "path": "kernel-index/" + identifier, "kind": "kernel-index",
            "CFBundleIdentifier": identifier, "loaded": identifier in loaded,
            "kernel_fileset": identifier in fileset,
        })
    groups = {}
    for record in records:
        path = record["path"]
        # Keep user-installed third-party paths and properties in the local JSON.
        if not path.startswith(("/System/", "kernel-index/")):
            continue
        rank, family = classify(record)
        groups.setdefault(rank, []).append((family, record))

    destination.mkdir()
    index = ["# J413 component catalog", "", f"Mac model `{report['model']}`, macOS build "
             f"`{report['macos_build']}`.", "",
             "One evidence sheet per system component and any collection-only identifiers.",
             "Priority orders investigation for Windows on the 13-inch M2 Air. "
             "PU preserves components without a verified role.", "",
             "[Platform research and source references](PLATFORM.md) · [WDK project index](WDK-PROJECTS.md) · [Rosetta and x86Support](ROSETTA.md)", ""]
    for rank, label in LABELS.items():
        entries = groups.get(rank, [])
        index += [f"## {rank} · {label} ({len(entries)})", ""]
        (destination / rank).mkdir()
        for family, record in sorted(entries, key=lambda item: (item[0], Path(item[1]["path"]).name.casefold(), item[1]["path"])):
            path = record["path"]
            stem = re.sub(r"[^A-Za-z0-9_.-]+", "-", Path(path).name).strip("-")[:100]
            suffix = hashlib.sha256(path.encode()).hexdigest()[:12]
            filename = f"{stem}-{suffix}.md"
            (destination / rank / filename).write_text(
                page(record, rank, family, report), encoding="utf-8"
            )
            index.append(f"- [{Path(path).name}]({rank}/{filename}) · {family}")
        index.append("")
    (destination / "README.md").write_text("\n".join(index), encoding="utf-8")
    return Counter({rank: len(entries) for rank, entries in groups.items()})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inventory", type=Path)
    parser.add_argument("new_output_directory", type=Path)
    args = parser.parse_args()
    report = json.loads(args.inventory.read_text(encoding="utf-8"))
    print(json.dumps(render(report, args.new_output_directory), sort_keys=True))


if __name__ == "__main__":
    main()
