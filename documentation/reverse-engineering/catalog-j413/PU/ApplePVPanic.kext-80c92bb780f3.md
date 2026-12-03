# ApplePVPanic.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/ApplePVPanic.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.ApplePVPanic`.
- Version: `1`.
- Declared executable: `ApplePVPanic`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.

### ApplePVPanicISA

- `IOClass` — `"ApplePVPanicISA"`
- `IOProviderClass` — `"IOACPIPlatformDevice"`
- `IONameMatch` — `"QEMU0001"`
- `observed_classes` — `[]`

### ApplePVPanicMMIO

- `IOClass` — `"ApplePVPanicMMIO"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"qemu,pvpanic-mmio"`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
