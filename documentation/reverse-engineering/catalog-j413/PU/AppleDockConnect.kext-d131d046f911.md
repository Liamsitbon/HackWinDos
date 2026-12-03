# AppleDockConnect.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleDockConnect.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleDockConnect`.
- Version: `1`.
- Declared executable: `AppleDockConnect`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.iokit.IOAccessoryManager`.
- Declared kernel dependency `com.apple.iokit.IOPortFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### AppleDockConnect

- `IOClass` — `"AppleDockConnect"`
- `IOProviderClass` — `"IOPlatformDevice"`
- `IONameMatch` — `["dock,connect"]`
- `observed_classes` — `[]`

### AppleDockConnectAIC

- `IOClass` — `"AppleDockConnectAIC"`
- `IOProviderClass` — `"IOPlatformDevice"`
- `IONameMatch` — `["dock,connect,aic"]`
- `observed_classes` — `[]`

### AppleDockConnectGPIO

- `IOClass` — `"AppleDockConnectGPIO"`
- `IOProviderClass` — `"IOPlatformDevice"`
- `IONameMatch` — `["dock,connect,gpio"]`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
