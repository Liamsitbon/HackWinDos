# AppleAOPAudio.kext

Priority **P2** · Filesystem access and daily-use hardware.

Family **audio**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleAOPAudio.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleAOPAudio`.
- Version: `600.1`.
- Declared executable: `AppleAOPAudio`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.driver.AppleEmbeddedAudioLibs`.
- Declared kernel dependency `com.apple.driver.AppleSPU`.
- Declared kernel dependency `com.apple.iokit.IOAudio2Family`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### AppleAOPAudioAmpManagerDevice

- `IOClass` — `"AppleAOPAudioAmpManagerDevice"`
- `IOProviderClass` — `"AppleAOPAudioDeviceNode"`
- `IONameMatch` — `["audio-amp"]`
- `observed_classes` — `[]`

### AppleAOPAudioButtonHapticDevice

- `IOClass` — `"AppleAOPAudioButtonHapticDevice"`
- `IOProviderClass` — `"AppleAOPAudioDeviceNode"`
- `IONameMatch` — `["audio-aop-bhap", "audio-bhap"]`
- `observed_classes` — `[]`

### AppleAOPAudioButtonOutput

- `IOClass` — `"AppleAOPAudioButtonOutputDevice"`
- `IOProviderClass` — `"AppleAOPAudioDeviceNode"`
- `IONameMatch` — `["audio-aop-buttonout", "audio-buttonout"]`
- `observed_classes` — `[]`

### AppleAOPAudioClientManager

- `IOClass` — `"AppleAOPAudioClientManager"`
- `IOProviderClass` — `"AppleAOPAudioDeviceNode"`
- `IONameMatch` — `["audio-hp", "audio-aop-ldcm", "audio-aop-hawking", "audio-leap-internal-loopback", "audio-leap-mca-loopback", "audio-aop-speaker-manager", "audio-aud-mca-baseband", "audio-aud-mca-loopback", "audio-aop-mca2-pmgr", "audio-aop-mca3-pmgr", "audio-aop-mca4-pmgr", "audio-aop-mca5-pmgr"]`
- `observed_classes` — `["AppleAOPAudioClientManager"]`

### AppleAOPAudioController

- `IOClass` — `"AppleAOPAudioController"`
- `IOProviderClass` — `"AppleSPUAppInterface"`
- `IONameMatch` — `["aop-audio"]`
- `observed_classes` — `["AppleAOPAudioController"]`

### AppleAOPAudioDevice

- `IOClass` — `"AppleAOPAudioDevice"`
- `IOProviderClass` — `"AppleAOPAudioDeviceNode"`
- `IONameMatch` — `["audio-aop-edt-config"]`
- `observed_classes` — `[]`

### AppleAOPAudioDeviceProvider

- `IOClass` — `"AppleAOPAudioDeviceProvider"`
- `IOProviderClass` — `"AppleAOPAudioDeviceNode"`
- `IOPropertyMatchKeys` — `["compatible"]`
- `observed_classes` — `[]`

### AppleAOPAudioFWdtAssetManagerDevice

- `IOClass` — `"AppleAOPAudioFWdtAssetManagerDevice"`
- `IOProviderClass` — `"AppleAOPAudioDeviceNode"`
- `IONameMatch` — `["audio-fwdt-asset-mgr"]`
- `observed_classes` — `[]`

### AppleAOPAudioHallDevice

- `IOClass` — `"AppleAOPAudioHallDevice"`
- `IOProviderClass` — `"IOService"`
- `IONameMatch` — `["audio-hall", "audio-aop-hall"]`
- `observed_classes` — `[]`

### AppleAOPAudioHapticControlDevice

- `IOClass` — `"AppleAOPAudioDeviceProvider"`
- `IOProviderClass` — `"AppleAOPAudioDeviceNode"`
- `IOPropertyMatchKeys` — `["compatible"]`
- `observed_classes` — `[]`

### AppleAOPAudioHapticDebugControlDevice

- `IOClass` — `"AppleAOPAudioDeviceProvider"`
- `IOProviderClass` — `"AppleAOPAudioDeviceNode"`
- `IOPropertyMatchKeys` — `["compatible"]`
- `observed_classes` — `[]`

### AppleAOPAudioHapticLEAP

- `IOClass` — `"AppleAOPAudioHapticLEAP"`
- `IOProviderClass` — `"AppleAOPAudioDeviceNode"`
- `IONameMatch` — `["audio-aop-haptic-leap", "audio-haptic-leap"]`
- `observed_classes` — `[]`

### AppleAOPAudioLEAP

- `IOClass` — `"AppleAOPAudioLEAP"`
- `IOProviderClass` — `"AppleAOPAudioDeviceNode"`
- `IONameMatch` — `["audio-aop-leap", "audio-leap"]`
- `observed_classes` — `[]`

### AppleAOPAudioLEAPClientManager

- `IOClass` — `"AppleAOPAudioLEAPClientManager"`
- `IOProviderClass` — `"AppleAOPAudioDeviceNode"`
- `IONameMatch` — `["audio-aop-hapticmgr", "audio-hapticmgr"]`
- `observed_classes` — `[]`

### AppleAOPAudioLPMicInDevice

- `IOClass` — `"AppleAOPAudioLPMicInDevice"`
- `IOProviderClass` — `"AppleAOPAudioDeviceNode"`
- `IONameMatch` — `["audio-lp-mic-in", "audio-aop-lp-mic-in"]`
- `observed_classes` — `["AppleAOPAudioLPMicInDevice"]`

### AppleAOPAudioMCA2Device

- `IOClass` — `"AppleAOPAudioMCA2Device"`
- `IOProviderClass` — `"AppleAOPAudioDeviceNode"`
- `IONameMatch` — `["audio-mca0", "audio-mca1"]`
- `observed_classes` — `[]`

### AppleAOPAudioPCMAssetManagerDevice

- `IOClass` — `"AppleAOPAudioPCMAssetManagerDevice"`
- `IOProviderClass` — `"AppleAOPAudioDeviceNode"`
- `IONameMatch` — `["audio-aop-pcmaudiomgr", "audio-pcmaudiomgr", "audio-hw-pcm-audiomgr"]`
- `observed_classes` — `[]`

### AppleAOPAudioPDM2Device

- `IOClass` — `"AppleAOPAudioPDM2Device"`
- `IOProviderClass` — `"AppleAOPAudioDeviceNode"`
- `IONameMatch` — `["audio-aop-pdm2", "audio-pdm2"]`
- `observed_classes` — `["AppleAOPAudioPDM2Device"]`

### AppleAOPAudioSpeakerClientManager

- `IOClass` — `"AppleAOPAudioSpeakerClientManager"`
- `IOProviderClass` — `"AppleAOPAudioDeviceNode"`
- `IONameMatch` — `["audio-aop-spkrmgr", "audio-spkrmgr"]`
- `observed_classes` — `[]`

### AppleAOPAudioSpeakerControlDevice

- `IOClass` — `"AppleAOPAudioDeviceProvider"`
- `IOProviderClass` — `"AppleAOPAudioDeviceNode"`
- `IOPropertyMatchKeys` — `["compatible"]`
- `observed_classes` — `[]`

## Windows boundary

Verify AOP, MCA, codec and amp transport. Separate capture, headphones and speakers. Speaker playback requires hardware protection.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
