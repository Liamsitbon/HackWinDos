# IOAVFamily.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/IOAVFamily.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.iokit.IOAVFamily`.
- Version: `1.0.0`.
- Declared executable: `IOAVFamily`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.driver.AppleAudioClockLibs`.
- Declared kernel dependency `com.apple.driver.AppleIISController`.
- Declared kernel dependency `com.apple.iokit.IOAudio2Family`.
- Declared kernel dependency `com.apple.iokit.IOCECFamily`.
- Declared kernel dependency `com.apple.iokit.IOHDCPFamily`.
- Declared kernel dependency `com.apple.kec.Libm`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### AppleARMIISAudioLinkDelegate

- `IOClass` — `"AppleIISAudioLinkDelegate"`
- `IOProviderClass` — `"AppleARMIISDevice"`
- `IONameMatch` — `"audio-data,hdmi"`
- `observed_classes` — `[]`

### IOAVAudioDriver

- `IOClass` — `"IOAVAudioDriver"`
- `IOProviderClass` — `"IOAVAudioInterface"`
- `observed_classes` — `[]`

### IOAVCECService

- `IOClass` — `"IOAVCECService"`
- `IOProviderClass` — `"DCPAVCECInterfaceProxy"`
- `observed_classes` — `[]`

### IOAVService

- `IOClass` — `"IOAVService"`
- `IOProviderClass` — `"IOAVDevice"`
- `observed_classes` — `[]`

### IOAVSplitDisplay

- `IOClass` — `"IOAVSplitDisplay"`
- `IOProviderClass` — `"IOAVSliceVideoInterface"`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
