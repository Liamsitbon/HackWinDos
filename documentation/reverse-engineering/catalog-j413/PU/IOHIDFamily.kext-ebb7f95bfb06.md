# IOHIDFamily.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/IOHIDFamily.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.iokit.IOHIDFamily`.
- Version: `2.0.0`.
- Declared executable: `IOHIDFamily`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.iokit.CoreAnalyticsFamily`.
- Declared kernel dependency `com.apple.iokit.IOReportFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.dsep`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### HID Game Controller Pointing Driver

- `IOClass` — `"IOHIDEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### IOFastPath Support Merger

- `IOClass` — `"IOHIDProviderPropertyMerger"`
- `IOProviderClass` — `"IOHIDDevice"`
- `observed_classes` — `[]`

### IOHIDBTCETimeSyncService

- `IOClass` — `"IOHIDBTCETimeSyncService"`
- `IOProviderClass` — `"IOHIDDevice"`
- `IOPropertyMatchKeys` — `["HIDTimeSyncProtocol"]`
- `observed_classes` — `[]`

### IOHIDEventServiceUserClient

- `IOClass` — `"IOHIDProviderPropertyMerger"`
- `IOProviderClass` — `"IOHIDEventService"`
- `observed_classes` — `[]`

### IOHIDLibUserClient

- `IOClass` — `"IOHIDProviderPropertyMerger"`
- `IOProviderClass` — `"IOHIDDevice"`
- `observed_classes` — `[]`

### IOHIDResource

- `IOClass` — `"IOHIDResource"`
- `IOProviderClass` — `"IOResources"`
- `observed_classes` — `["IOHIDResource"]`

### IOHIDSystem

- `IOClass` — `"IOHIDSystem"`
- `IOProviderClass` — `"IOResources"`
- `observed_classes` — `["IOHIDSystem"]`

### R1 Merge

- `IOClass` — `"IOHIDProviderPropertyMerger"`
- `IOProviderClass` — `"IOHIDDevice"`
- `IOPropertyMatchKeys` — `["PrimaryUsage", "PrimaryUsagePage"]`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
