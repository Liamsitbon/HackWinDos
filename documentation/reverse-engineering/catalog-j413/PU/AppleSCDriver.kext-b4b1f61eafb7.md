# AppleSCDriver.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleSCDriver.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleSCDriver`.
- Version: `30.27`.
- Declared executable: `AppleSCDriver`.
- Loaded kernel ID: no.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleA7IOP`.
- Declared kernel dependency `com.apple.driver.AppleFirmwareKit`.
- Declared kernel dependency `com.apple.driver.IOSlaveProcessor`.
- Declared kernel dependency `com.apple.driver.RTBuddy`.
- Declared kernel dependency `com.apple.iokit.CoreAnalyticsFamily`.
- Declared kernel dependency `com.apple.iokit.IOSurface`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.private`.

### SCodecHost

- `IOClass` — `"SCodecHost"`
- `IOProviderClass` — `"RTBuddyEndpointService"`
- `IONameMatch` — `["SCODECEndpoint1", "SCODEC1Endpoint1"]`
- `observed_classes` — `[]`

### SCodecHostAFKMailboxEndpoint

- `IOClass` — `"AFKEPKextV2"`
- `IOProviderClass` — `"RTBuddyEndpointService"`
- `IONameMatch` — `["SCODECEndpoint3", "SCODECEndpoint4"]`
- `observed_classes` — `[]`

### SCodecHostCommsEpic

- `IOClass` — `"SCodecHostCommsEpic"`
- `IOProviderClass` — `"AFKEndpointInterface"`
- `IONameMatch` — `"SCodecHostCommsService"`
- `observed_classes` — `[]`

### SCodecHostSystemEpic

- `IOClass` — `"SCodecHostSystemEpic"`
- `IOProviderClass` — `"AFKEndpointInterface"`
- `IONameMatch` — `"SCodecHostSystemService"`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
