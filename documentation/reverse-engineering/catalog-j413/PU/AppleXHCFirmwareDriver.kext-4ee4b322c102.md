# AppleXHCFirmwareDriver.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleXHCFirmwareDriver.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleXHCFirmwareDriver`.
- Version: `1.0.0`.
- Declared executable: `AppleXHCFirmwareDriver`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.RTBuddy`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### XHCFWDriverLoggerEndpoint-AUSS0

- `IOClass` — `"XHCFWDriverLoggerEndpoint"`
- `IOProviderClass` — `"RTBuddyEndpointService"`
- `IONameMatch` — `"AUSS0Endpoint2"`
- `observed_classes` — `[]`

### XHCFWDriverLoggerEndpoint-AUSS1

- `IOClass` — `"XHCFWDriverLoggerEndpoint"`
- `IOProviderClass` — `"RTBuddyEndpointService"`
- `IONameMatch` — `"AUSS1Endpoint2"`
- `observed_classes` — `[]`

### XHCFWDriverMgmtEndpoint-AUSS0

- `IOClass` — `"XHCFWDriverMgmtEndpoint"`
- `IOProviderClass` — `"RTBuddyEndpointService"`
- `IONameMatch` — `"AUSS0Endpoint1"`
- `observed_classes` — `[]`

### XHCFWDriverMgmtEndpoint-AUSS1

- `IOClass` — `"XHCFWDriverMgmtEndpoint"`
- `IOProviderClass` — `"RTBuddyEndpointService"`
- `IONameMatch` — `"AUSS1Endpoint1"`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
