# AudioDMAController_T605x.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AudioDMAController_T605x.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AudioDMAController-T605x`.
- Version: `620.2`.
- Declared executable: `AudioDMAController_T605x`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.driver.AppleEmbeddedAudioLibs`.
- Declared kernel dependency `com.apple.driver.AudioDMACLLTEscalationDetector-T6050`.
- Declared kernel dependency `com.apple.driver.AudioDMAFamily`.
- Declared kernel dependency `com.apple.driver.DMAChannelProxy`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.

### ADMAChannelInterface

- `IOClass` — `"ADMAChannelInterface"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["audio-dma-channel,v4p0"]`
- `observed_classes` — `[]`

### AudioDMAController

- `IOClass` — `"AudioDMAController"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["admac,t605x", "admac,t6050", "admac-evolution,t605x", "admac-evolution,t6050"]`
- `observed_classes` — `["AudioDMAController"]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
