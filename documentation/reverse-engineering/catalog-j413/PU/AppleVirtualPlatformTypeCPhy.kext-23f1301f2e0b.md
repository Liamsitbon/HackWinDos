# AppleVirtualPlatformTypeCPhy.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleTypeCPhy.kext/Contents/PlugIns/AppleVirtualPlatformTypeCPhy.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleVirtualPlatformTypeCPhy`.
- Version: `1`.
- Declared executable: `AppleVirtualPlatformTypeCPhy`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleTypeCPhy`.
- Declared kernel dependency `com.apple.driver.IOSlaveProcessor`.
- Declared kernel dependency `com.apple.driver.RTBuddy`.
- Declared kernel dependency `com.apple.iokit.IOAccessoryManager`.
- Declared kernel dependency `com.apple.iokit.IOPortFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.

### AppleTypeCPhyCIO80PhyMBI

- `IOClass` — `"AppleTypeCPhyCIO80PhyMBI"`
- `IOProviderClass` — `"RTBuddyEndpointService"`
- `IONameMatch` — `["ACIOPHY0Endpoint1", "ACIOPHY1Endpoint1", "ACIOPHY2Endpoint1", "ACIOPHY3Endpoint1", "ACIOPHY4Endpoint1", "ACIOPHY5Endpoint1", "ACIOPHY6Endpoint1", "ACIOPHY7Endpoint1"]`
- `observed_classes` — `[]`

### AppleVirtualPlatformTypeCPhy

- `IOClass` — `"AppleVirtualPlatformTypeCPhy"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"atc-phy,avp"`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
