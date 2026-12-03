# AppleIPCAudioController.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleIPCAudioController.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleIPCAudioController`.
- Version: `600.1`.
- Declared executable: `AppleIPCAudioController`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleAOPAudio`.
- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.driver.AppleEmbeddedAudioLibs`.
- Declared kernel dependency `com.apple.driver.AppleFirmwareKit`.
- Declared kernel dependency `com.apple.iokit.IOAudio2Family`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### AppleIPCAudioControlDevice

- `IOClass` — `"AppleAOPAudioDeviceProvider"`
- `IOProviderClass` — `"AppleAOPAudioDeviceNode"`
- `IOPropertyMatchKeys` — `["compatible"]`
- `observed_classes` — `[]`

### AppleIPCAudioController

- `IOClass` — `"AppleIPCAudioController"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IOPropertyMatchKeys` — `["compatible"]`
- `observed_classes` — `[]`

### AppleIPCAudioDebugControlDevice

- `IOClass` — `"AppleAOPAudioDeviceProvider"`
- `IOProviderClass` — `"AppleAOPAudioDeviceNode"`
- `IOPropertyMatchKeys` — `["compatible"]`
- `observed_classes` — `[]`

### AppleIPCAudioService

- `IOClass` — `"AppleIPCAudioService"`
- `IOProviderClass` — `"AFKMailboxEndpointInterface"`
- `IONameMatch` — `"RemoteAudioService"`
- `observed_classes` — `[]`

### BoraAudioEndpoints

- `IOClass` — `"AFKACIPCEndpoint"`
- `IOProviderClass` — `"RTBuddyEndpointService"`
- `IONameMatch` — `["bora-audlEndpoint1", "bora-audlEndpoint2", "bora-audlEndpoint3"]`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
