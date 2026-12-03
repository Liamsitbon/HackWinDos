# AppleH15MCD.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleH15MCD.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleH15MCD`.
- Version: `1`.
- Declared executable: `AppleH15MCD`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.driver.AppleEverestErrorHandler`.
- Declared kernel dependency `com.apple.iokit.IOReportFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### AppleH15IO

- `IOClass` — `"AppleH15IO"`
- `IOProviderClass` — `"IOPlatformDevice"`
- `IONameMatch` — `"arm-io,t6031"`
- `observed_classes` — `[]`

### AppleH15MemCacheController

- `IOClass` — `"AppleH15MemCacheController"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"mcc,t6031"`
- `observed_classes` — `[]`

### AppleH15PlatformErrorHandler

- `IOClass` — `"AppleH15PlatformErrorHandler"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"error-handler,h15mcd"`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
