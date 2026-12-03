# AppleT8110.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleT8110.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleT8110`.
- Version: `1`.
- Declared executable: `AppleT8110`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.driver.AppleFireStormErrorHandler`.
- Declared kernel dependency `com.apple.iokit.IOReportFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### AppleT8110MemCacheController

- `IOClass` — `"AppleT8110MemCacheController"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"mcc,t8110"`
- `observed_classes` — `[]`

### AppleT8110PlatformErrorHandler

- `IOClass` — `"AppleT8110PlatformErrorHandler"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"error-handler,t8110"`
- `observed_classes` — `[]`

### AppleT8112MemCacheController

- `IOClass` — `"AppleT8112MemCacheController"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"mcc,t8112"`
- `observed_classes` — `["AppleT8112MemCacheController"]`

### AppleT8112PlatformErrorHandler

- `IOClass` — `"AppleT8112PlatformErrorHandler"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"error-handler,t8112"`
- `observed_classes` — `["AppleT8112PlatformErrorHandler"]`

### AppleT811xIO

- `IOClass` — `"AppleT811xIO"`
- `IOProviderClass` — `"IOPlatformDevice"`
- `IONameMatch` — `["arm-io,t8110", "arm-io,t8112"]`
- `observed_classes` — `["AppleT811xIO"]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
