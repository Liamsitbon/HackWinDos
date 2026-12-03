# AFKACIPCKext.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AFKACIPCKext.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AFKACIPC`.
- Version: `1`.
- Declared executable: `unavailable`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

No kernel dependency listed in the collected metadata.

### AppleIPCAudioService-override

- `IOClass` — `"AppleIPCAudioService"`
- `IOProviderClass` — `"AFKEndpointInterface"`
- `IONameMatch` — `"RemoteAudioService"`
- `observed_classes` — `[]`

### ControlEndpoints

- `IOClass` — `"AFKACIPCEndpoint"`
- `IOProviderClass` — `"RTBuddyEndpointService"`
- `IONameMatch` — `["controlEndpoint2", "controlEndpoint3", "controlEndpoint5", "controlEndpoint6", "controlEndpoint7", "controlEndpoint8", "controlEndpoint9", "controlEndpoint10", "controlEndpoint11", "controlEndpoint12", "controlEndpoint13", "controlEndpoint14", "controlEndpoint15", "controlEndpoint16", "controlEndpoint17", "controlEndpoint18", "controlEndpoint19", "controlEndpoint20", "controlEndpoint21", "controlEndpoint22", "controlEndpoint23", "rtmuEndpoint1", "rtmuEndpoint2"]`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
