# AppleMAX98360Amp.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleEmbeddedAudio.kext/Contents/PlugIns/AppleMAX98360Amp.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleMAX98360Amp`.
- Version: `1020.2`.
- Declared executable: `AppleMAX98360Amp`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.driver.AppleEmbeddedAudio`.
- Declared kernel dependency `com.apple.driver.AppleIISController`.
- Declared kernel dependency `com.apple.iokit.AppleARMIISAudio`.
- Declared kernel dependency `com.apple.iokit.IOAudio2Family`.
- Declared kernel dependency `com.apple.iokit.IOHIDFamily`.
- Declared kernel dependency `com.apple.iokit.IOPAudioDriverFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.

### AppleMAX98360Audio

- `IOClass` — `"AppleMAX98360Amp"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["audio-control,max98360"]`
- `observed_classes` — `[]`

### AppleMAX98360IOPAudio

- `IOClass` — `"AppleMAX98360Amp"`
- `IOProviderClass` — `"IOPAudioNode"`
- `IONameMatch` — `["audio-control,max98360"]`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
