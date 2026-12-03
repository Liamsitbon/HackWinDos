# IOPAudioVoiceTriggerDevice.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/IOPAudioVoiceTriggerDevice.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.IOPAudioVoiceTriggerDevice`.
- Version: `600.6`.
- Declared executable: `IOPAudioVoiceTriggerDevice`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleEmbeddedAudioLibs`.
- Declared kernel dependency `com.apple.driver.ExclavesAudioKext`.
- Declared kernel dependency `com.apple.iokit.IOPAudioDriverFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.

### IOPAudioIsolatedVoiceTriggerDevice

- `IOClass` — `"IOPAudioIsolatedVoiceTriggerDevice"`
- `IOProviderClass` — `"IOPAudioNode"`
- `IONameMatch` — `["iop-audio,isolated-vt-device"]`
- `observed_classes` — `[]`

### IOPAudioVoiceTriggerDevice

- `IOClass` — `"IOPAudioVoiceTriggerDevice"`
- `IOProviderClass` — `"IOPAudioNode"`
- `IONameMatch` — `["iop-audio,vt-device"]`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
