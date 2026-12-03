# ApplePMP.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/ApplePMP.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.ApplePMP`.
- Version: `1`.
- Declared executable: `ApplePMP`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleA7IOP`.
- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.driver.IOSlaveProcessor`.
- Declared kernel dependency `com.apple.driver.RTBuddy`.
- Declared kernel dependency `com.apple.iokit.IOHIDFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.

### ApplePMP

- `IOClass` — `"ApplePMP"`
- `IOProviderClass` — `"RTBuddyEndpointService"`
- `IONameMatch` — `"PMPEndpoint1"`
- `observed_classes` — `[]`

### ApplePMPThermal

- `IOClass` — `"ApplePMPThermal"`
- `IOProviderClass` — `"RTBuddyEndpointService"`
- `IONameMatch` — `"PMPEndpoint2"`
- `observed_classes` — `[]`

### ApplePMPv2

- `IOClass` — `"ApplePMPv2"`
- `IOProviderClass` — `"RTBuddyEndpointService"`
- `IONameMatch` — `["PMPEndpoint1", "PMP0Endpoint1", "PMP1Endpoint1"]`
- `observed_classes` — `["ApplePMPv2"]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
