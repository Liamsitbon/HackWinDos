# AppleT6000.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleT6000.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleT6000`.
- Version: `1`.
- Declared executable: `AppleT6000`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.driver.AppleFireStormErrorHandler`.
- Declared kernel dependency `com.apple.driver.AppleSMC`.
- Declared kernel dependency `com.apple.iokit.IOReportFamily`.
- Declared kernel dependency `com.apple.iokit.IOUSBHostFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### AppleT6000MemCacheController

- `IOClass` — `"AppleT6000MemCacheController"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"mcc,t6000"`
- `observed_classes` — `[]`

### AppleT6000PlatformErrorHandler

- `IOClass` — `"AppleT6000PlatformErrorHandler"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"error-handler,t6000"`
- `observed_classes` — `[]`

### AppleT6000SleepPower

- `IOClass` — `"AppleT6000SleepPower"`
- `IOProviderClass` — `"AppleSMCInterface"`
- `IONameMatch` — `"sleep-pwr-policy"`
- `observed_classes` — `[]`

### AppleT600xIO

- `IOClass` — `"AppleT600xIO"`
- `IOProviderClass` — `"IOPlatformDevice"`
- `IONameMatch` — `"arm-io,t6000"`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
