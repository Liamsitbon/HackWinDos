# DCPAVFamilyProxy.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/DCPAVFamilyProxy.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.DCPAVFamilyProxy`.
- Version: `1`.
- Declared executable: `DCPAVFamilyProxy`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.driver.AppleFirmwareKit`.
- Declared kernel dependency `com.apple.iokit.IOAVFamily`.
- Declared kernel dependency `com.apple.kpi.iokit`.

### DCPAVAudioDMADelegate

- `IOClass` — `"DCPAVAudioDMADelegate"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["dp-audio", "dp-audio0", "dp-audio1", "dp-audio2", "dp-audio3", "dp-audio4", "dp-audio5", "dp-audio6", "dp-audio7", "dp-audio8", "dp-audio9"]`
- `observed_classes` — `["DCPAVAudioDMADelegate"]`

### DCPAVAudioDriver

- `IOClass` — `"DCPAVAudioDriver"`
- `IOProviderClass` — `"DCPAVAudioInterfaceProxy"`
- `observed_classes` — `[]`

### DCPAVAudioInterfaceProxy

- `IOClass` — `"DCPAVAudioInterfaceProxy"`
- `IOProviderClass` — `"AFKEndpointInterface"`
- `IOPropertyMatchKeys` — `["EPICName"]`
- `observed_classes` — `[]`

### DCPAVCECController

- `IOClass` — `"DCPAVCECController"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"cec-controller"`
- `observed_classes` — `[]`

### DCPAVCECInterfaceProxy

- `IOClass` — `"DCPAVCECInterfaceProxy"`
- `IOProviderClass` — `"AFKEndpointInterface"`
- `IOPropertyMatchKeys` — `["EPICName"]`
- `observed_classes` — `[]`

### DCPAVControllerProxy

- `IOClass` — `"DCPAVControllerProxy"`
- `IOProviderClass` — `"AFKEndpointInterface"`
- `IOPropertyMatchKeys` — `["EPICName"]`
- `observed_classes` — `["DCPAVControllerProxy"]`

### DCPAVDeviceProxy

- `IOClass` — `"DCPAVDeviceProxy"`
- `IOProviderClass` — `"AFKEndpointInterface"`
- `IOPropertyMatchKeys` — `["EPICName"]`
- `observed_classes` — `["DCPAVDeviceProxy"]`

### DCPAVPowerControllerProxy

- `IOClass` — `"DCPAVPowerControllerProxy"`
- `IOProviderClass` — `"AFKEndpointInterface"`
- `IOPropertyMatchKeys` — `["EPICName"]`
- `observed_classes` — `["DCPAVPowerControllerProxy"]`

### DCPAVRemoteSACControllerProxy

- `IOClass` — `"DCPAVRemoteSACControllerProxy"`
- `IOProviderClass` — `"AFKEndpointInterface"`
- `IOPropertyMatchKeys` — `["EPICName"]`
- `observed_classes` — `["DCPAVRemoteSACControllerProxy"]`

### DCPAVSACController

- `IOClass` — `"DCPAVSACController"`
- `IOProviderClass` — `"IOService"`
- `IONameMatch` — `["dcp-sac-controller", "dcp0-sac-controller", "dcp1-sac-controller"]`
- `observed_classes` — `["DCPAVSACController"]`

### DCPAVServiceProxy

- `IOClass` — `"DCPAVServiceProxy"`
- `IOProviderClass` — `"AFKEndpointInterface"`
- `IOPropertyMatchKeys` — `["EPICName"]`
- `observed_classes` — `["DCPAVServiceProxy"]`

### DCPAVVideoInterfaceProxy

- `IOClass` — `"DCPAVVideoInterfaceProxy"`
- `IOProviderClass` — `"AFKEndpointInterface"`
- `IOPropertyMatchKeys` — `["EPICName"]`
- `observed_classes` — `["DCPAVVideoInterfaceProxy"]`

### DCPFirmwareService

- `IOClass` — `"AFKFirmwareService"`
- `IOProviderClass` — `"RTBuddyService"`
- `IOPropertyMatchKeys` — `["role"]`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
