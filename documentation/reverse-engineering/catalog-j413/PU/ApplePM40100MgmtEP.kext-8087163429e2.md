# ApplePM40100MgmtEP.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/ApplePM40100MgmtEP.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.ApplePM40100MgmtEP`.
- Version: `1`.
- Declared executable: `ApplePM40100MgmtEP`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.iokit.IOPCIFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### ApplePM40100Bridge

- `IOClass` — `"ApplePM40100Bridge"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IOPCIClassMatch` — `"0x06040000&0xffff0000"`
- `observed_classes` — `[]`

### ApplePM40100MgmtEP

- `IOClass` — `"ApplePM40100MgmtEP"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IOPCIClassMatch` — `"0x05800000&0xffff0000"`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
