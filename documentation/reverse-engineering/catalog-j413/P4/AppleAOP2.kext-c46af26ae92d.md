# AppleAOP2.kext

Priority **P4** · Apple runtime, app components and alternatives without J413 evidence.

Family **unqualified-variant**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleAOP2.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleAOP2`.
- Version: `1.0`.
- Declared executable: `AppleAOP2`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.driver.AppleFirmwareKit`.
- Declared kernel dependency `com.apple.driver.RTBuddy`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.

### AOP2AFKTightbeamEndpoints

- `IOClass` — `"AppleAOP2KextTightbeamEndpoint"`
- `IOProviderClass` — `"AFKEndpointInterface"`
- `IONameMatch` — `["aop2.system-iopm-aop2.system-iopm.ap.client-rev"]`
- `observed_classes` — `[]`

### AOP2Endpoints

- `IOClass` — `"AFKEPKextV2"`
- `IOProviderClass` — `"RTBuddyEndpointService"`
- `IONameMatch` — `["AOP2Endpoint1", "AOP2Endpoint2", "AOP2Endpoint3", "AOP2Endpoint4", "AOP2Endpoint5", "AOP2Endpoint6", "AOP2Endpoint7", "AOP2Endpoint8", "AOP2Endpoint9", "AOP2Endpoint10", "AOP2Endpoint11", "AOP2Endpoint12", "AOP2Endpoint13", "AOP2Endpoint14", "AOP2Endpoint15", "AOP2Endpoint16", "AOP2Endpoint17", "AOP2Endpoint18", "AOP2Endpoint19", "AOP2Endpoint20", "AOP2Endpoint21", "AOP2Endpoint22", "AOP2Endpoint23", "AOP2Endpoint24"]`
- `observed_classes` — `[]`

### AOP2FirmwareService

- `IOClass` — `"AFKFirmwareService"`
- `IOProviderClass` — `"RTBuddyService"`
- `IOPropertyMatchKeys` — `["role"]`
- `observed_classes` — `[]`

### AppleAOP2IOPMService

- `IOClass` — `"AppleAOP2IOPMService"`
- `IOProviderClass` — `"AppleAOP2KextTightbeamEndpoint"`
- `IONameMatch` — `["aop2.system-iopm-aop2.system-iopm.ap.client-rev"]`
- `observed_classes` — `[]`

### AppleAOP2SystemDriver

- `IOClass` — `"AppleAOP2SystemDriver"`
- `IOProviderClass` — `"AFKMailboxEndpointInterface"`
- `IONameMatch` — `["system-manager"]`
- `observed_classes` — `[]`

## Windows boundary

Confirm board, chip and provider before assigning this inactive variant to the J413 hardware path.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
