# AppleA7IOP-ASCWrap-v8.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleA7IOP-ASCWrap-v8.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleA7IOP-ASCWrap-v8`.
- Version: `1.0.2`.
- Declared executable: `AppleA7IOP-ASCWrap-v8`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleA7IOP`.
- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.driver.IOSlaveProcessor`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.

### AppleASCWrapV8

- `IOClass` — `"AppleASCWrapV8"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["iop,ascwrap-v8"]`
- `observed_classes` — `[]`

### AppleASCWrapV8ANE

- `IOClass` — `"AppleASCWrapV8ANE"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["iop-ane,ascwrap-v8"]`
- `observed_classes` — `[]`

### AppleASCWrapV8SEP

- `IOClass` — `"AppleASCWrapV8SEP"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["iop-sep,ascwrap-v8"]`
- `observed_classes` — `[]`

### AppleASCWrapV8SISP

- `IOClass` — `"AppleASCWrapV8SISP"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["iop-isp,ascwrap-v8"]`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
