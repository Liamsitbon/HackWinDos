# AppleFirmwareKit.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleFirmwareKit.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleFirmwareKit`.
- Version: `1`.
- Declared executable: `AppleFirmwareKit`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleA7IOP`.
- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.driver.AppleFirmwareUpdateKext`.
- Declared kernel dependency `com.apple.driver.AppleSMC`.
- Declared kernel dependency `com.apple.driver.IOSlaveProcessor`.
- Declared kernel dependency `com.apple.driver.RTBuddy`.
- Declared kernel dependency `com.apple.iokit.IOReportFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### AFKEchoTestEPIC

- `IOClass` — `"AFKEchoTestEPIC"`
- `IOProviderClass` — `"AFKEndpointInterface"`
- `IONameMatch` — `["ap_echo-test"]`
- `observed_classes` — `[]`

### AFKEndpointInterfaceRelay

- `IOClass` — `"AFKEndpointInterfaceRelay"`
- `IOProviderClass` — `"AFKEndpointInterface"`
- `IOPropertyMatchKeys` — `["EPIRelaySupport"]`
- `observed_classes` — `[]`

### AFKIOServiceClient-AppleARMBacklight

- `IOClass` — `"AFKIOServiceClient"`
- `IOProviderClass` — `"AFKEndpointInterface"`
- `IONameMatch` — `"afk-io-service-client"`
- `IOPropertyMatchKeys` — `["matching"]`
- `observed_classes` — `[]`

### AFKLocalMemoryDescriptorManager

- `IOClass` — `"AFKLocalMemoryDescriptorManager"`
- `IOProviderClass` — `"AFKEndpointInterface"`
- `IOPropertyMatchKeys` — `["md-allocator"]`
- `observed_classes` — `["AFKLocalMemoryDescriptorManager"]`

### AFKRemoteSMCClient-AppleSMC

- `IOClass` — `"AFKRemoteSMCClient"`
- `IOProviderClass` — `"AFKEndpointInterface"`
- `IONameMatch` — `"afk-smc-client"`
- `IOPropertyMatchKeys` — `["matching"]`
- `observed_classes` — `[]`

### AFKResource

- `IOClass` — `"AFKResource"`
- `IOProviderClass` — `"IOResources"`
- `observed_classes` — `[]`

### AFKSharedMemoryMapServer

- `IOClass` — `"AFKSharedMemoryMapServer"`
- `IOProviderClass` — `"AFKEndpointInterface"`
- `IONameMatch` — `["afk-shmem-registry", "afk-shmem-test-registry"]`
- `observed_classes` — `[]`

### AFKSharedMemoryResource

- `IOClass` — `"AFKSharedMemoryResource"`
- `IOProviderClass` — `"IOResources"`
- `observed_classes` — `["AFKSharedMemoryResource"]`

### AFKTBTestClient

- `IOClass` — `"AFKTBTestClient"`
- `IOProviderClass` — `"AFKTightbeamEndpoint"`
- `IONameMatch` — `"tb-test-server-ep"`
- `observed_classes` — `[]`

### AFKTBTestServer

- `IOClass` — `"AFKTBTestServer"`
- `IOProviderClass` — `"AFKTightbeamEndpoint"`
- `IONameMatch` — `"tb-test-client-ep"`
- `observed_classes` — `[]`

### AFKTightbeamEndpoint

- `IOClass` — `"AFKTightbeamEndpoint"`
- `IOProviderClass` — `"AFKEndpointInterface"`
- `IOPropertyMatchKeys` — `["KEXTTBSupport"]`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
