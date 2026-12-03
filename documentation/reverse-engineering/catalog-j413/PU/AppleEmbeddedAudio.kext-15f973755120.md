# AppleEmbeddedAudio.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleEmbeddedAudio.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleEmbeddedAudio`.
- Version: `1020.2`.
- Declared executable: `AppleEmbeddedAudio`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.driver.AppleEmbeddedAudioLibs`.
- Declared kernel dependency `com.apple.driver.AppleIISController`.
- Declared kernel dependency `com.apple.iokit.AppleARMIISAudio`.
- Declared kernel dependency `com.apple.iokit.IOAudio2Family`.
- Declared kernel dependency `com.apple.iokit.IOHIDFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### AppleAOPMCALoopbackAudio

- `IOClass` — `"AppleSecondaryAudio"`
- `IOProviderClass` — `"AppleARMIISDevice"`
- `IONameMatch` — `"audio-data,audio-aop-mca-loopback"`
- `observed_classes` — `["AppleSecondaryAudio"]`

### AppleActuatorAudio

- `IOClass` — `"AppleActuatorSecondaryAudio"`
- `IOProviderClass` — `"AppleARMIISDevice"`
- `IONameMatch` — `"audio-data,actuator"`
- `observed_classes` — `[]`

### AppleBasebandAudio

- `IOClass` — `"AppleSecondaryAudio"`
- `IOProviderClass` — `"AppleARMIISDevice"`
- `IONameMatch` — `"audio-data,baseband"`
- `observed_classes` — `["AppleSecondaryAudio"]`

### AppleBasebandVoice

- `IOClass` — `"AppleSecondaryAudio"`
- `IOProviderClass` — `"AppleARMIISDevice"`
- `IONameMatch` — `"audio-data,baseband-voice"`
- `observed_classes` — `["AppleSecondaryAudio"]`

### AppleBluetoothVoice

- `IOClass` — `"AppleSecondaryAudio"`
- `IOProviderClass` — `"AppleARMIISDevice"`
- `IONameMatch` — `"audio-data,bluetooth-voice"`
- `observed_classes` — `["AppleSecondaryAudio"]`

### AppleCS42L83InputAudio

- `IOClass` — `"AppleSecondaryAudio"`
- `IOProviderClass` — `"AppleARMIISDevice"`
- `IONameMatch` — `"audio-data,cs42l83-input"`
- `observed_classes` — `["AppleSecondaryAudio"]`

### AppleCS42L84InputAudio

- `IOClass` — `"AppleSecondaryAudio"`
- `IOProviderClass` — `"AppleARMIISDevice"`
- `IONameMatch` — `"audio-data,cs42l84-input"`
- `observed_classes` — `["AppleSecondaryAudio"]`

### AppleDSPDebug1

- `IOClass` — `"AppleSecondaryAudio"`
- `IOProviderClass` — `"AppleARMIISDevice"`
- `IONameMatch` — `"audio-data,dsp-debug1"`
- `observed_classes` — `["AppleSecondaryAudio"]`

### AppleDSPDebug2

- `IOClass` — `"AppleSecondaryAudio"`
- `IOProviderClass` — `"AppleARMIISDevice"`
- `IONameMatch` — `"audio-data,dsp-debug2"`
- `observed_classes` — `["AppleSecondaryAudio"]`

### AppleExtendedHapticDebug

- `IOClass` — `"AppleSecondaryAudio"`
- `IOProviderClass` — `"AppleARMIISDevice"`
- `IONameMatch` — `"audio-data,ext-haptic-debug"`
- `observed_classes` — `["AppleSecondaryAudio"]`

### AppleExternalAudio

- `IOClass` — `"AppleExternalSecondaryAudio"`
- `IOProviderClass` — `"AppleARMIISDevice"`
- `IONameMatch` — `"audio-data,external"`
- `observed_classes` — `["AppleExternalSecondaryAudio"]`

### AppleHalogen

- `IOClass` — `"AppleSecondaryAudio"`
- `IOProviderClass` — `"AppleARMIISDevice"`
- `IONameMatch` — `"audio-data,halogen"`
- `observed_classes` — `["AppleSecondaryAudio"]`

### AppleHapticDebug

- `IOClass` — `"AppleSecondaryAudio"`
- `IOProviderClass` — `"AppleARMIISDevice"`
- `IONameMatch` — `"audio-data,haptic-debug"`
- `observed_classes` — `["AppleSecondaryAudio"]`

### AppleHapticsExternalAudio

- `IOClass` — `"AppleHapticsExternalSecondaryAudio"`
- `IOProviderClass` — `"AppleARMIISDevice"`
- `IONameMatch` — `"audio-data,haptics-external"`
- `observed_classes` — `[]`

### AppleHawkingAudio

- `IOClass` — `"AppleSecondaryAudio"`
- `IOProviderClass` — `"AppleARMIISDevice"`
- `IONameMatch` — `"audio-data,hawking"`
- `observed_classes` — `["AppleSecondaryAudio"]`

### AppleLoopbackAudio

- `IOClass` — `"AppleSecondaryAudio"`
- `IOProviderClass` — `"AppleARMIISDevice"`
- `IONameMatch` — `"audio-data,audio-loopback"`
- `observed_classes` — `["AppleSecondaryAudio"]`

### AppleMCKAudio

- `IOClass` — `"AppleMCKAudio"`
- `IOProviderClass` — `"AppleARMIISDevice"`
- `IONameMatch` — `"audio-data,mck-only"`
- `observed_classes` — `[]`

### AppleMaggieDebugAudio

- `IOClass` — `"AppleSecondaryAudio"`
- `IOProviderClass` — `"AppleARMIISDevice"`
- `IONameMatch` — `"audio-data,maggie-debug"`
- `observed_classes` — `["AppleSecondaryAudio"]`

### AppleMikeyBusSecondaryAudio

- `IOClass` — `"AppleSecondaryAudio"`
- `IOProviderClass` — `"AppleARMIISDevice"`
- `IONameMatch` — `"audio-data,mikeybus-secondary"`
- `observed_classes` — `["AppleSecondaryAudio"]`

### AppleReferenceAudio

- `IOClass` — `"AppleSecondaryAudio"`
- `IOProviderClass` — `"AppleARMIISDevice"`
- `IONameMatch` — `"audio-data,reference"`
- `observed_classes` — `["AppleSecondaryAudio"]`

### AppleSecondaryAudio

- `IOClass` — `"AppleSecondaryAudio"`
- `IOProviderClass` — `"AppleARMIISDevice"`
- `IONameMatch` — `"audio-data,secondary"`
- `observed_classes` — `["AppleSecondaryAudio"]`

### AppleTapAudio

- `IOClass` — `"AppleSecondaryAudio"`
- `IOProviderClass` — `"AppleARMIISDevice"`
- `IONameMatch` — `"audio-data,audio-tap"`
- `observed_classes` — `["AppleSecondaryAudio"]`

### AppleVirtualSecondary

- `IOClass` — `"AppleSecondaryAudio"`
- `IOProviderClass` — `"AppleARMIISDevice"`
- `IONameMatch` — `"audio-data,virtual-secondary"`
- `observed_classes` — `["AppleSecondaryAudio"]`

### AppleVoiceAudio

- `IOClass` — `"AppleSecondaryAudio"`
- `IOProviderClass` — `"AppleARMIISDevice"`
- `IONameMatch` — `"audio-data,voice"`
- `observed_classes` — `["AppleSecondaryAudio"]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
