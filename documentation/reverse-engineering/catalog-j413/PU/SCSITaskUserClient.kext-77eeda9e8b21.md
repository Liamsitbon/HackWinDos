# SCSITaskUserClient.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/IOSCSIArchitectureModelFamily.kext/Contents/PlugIns/SCSITaskUserClient.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.iokit.SCSITaskUserClient`.
- Version: `565.60.2`.
- Declared executable: `SCSITaskUserClient`.
- Loaded kernel ID: no.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.iokit.IOSCSIArchitectureModelFamily`.
- Declared kernel dependency `com.apple.iokit.IOStorageFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.

### BDIniter

- `IOClass` — `"SCSITaskUserClientIniter"`
- `IOProviderClass` — `"IOBDServices"`
- `observed_classes` — `[]`

### CDIniter

- `IOClass` — `"SCSITaskUserClientIniter"`
- `IOProviderClass` — `"IOCompactDiscServices"`
- `observed_classes` — `[]`

### DVDIniter

- `IOClass` — `"SCSITaskUserClientIniter"`
- `IOProviderClass` — `"IODVDServices"`
- `observed_classes` — `[]`

### GenericIniter

- `IOClass` — `"SCSITaskUserClientIniter"`
- `IOProviderClass` — `"IOSCSIPeripheralDeviceNub"`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
