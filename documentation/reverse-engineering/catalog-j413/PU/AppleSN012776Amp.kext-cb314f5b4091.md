# AppleSN012776Amp.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleEmbeddedAudio.kext/Contents/PlugIns/AppleSN012776Amp.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleSN012776Amp`.
- Version: `1020.2`.
- Declared executable: `AppleSN012776Amp`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.driver.AppleEmbeddedAudio`.
- Declared kernel dependency `com.apple.driver.AppleIISController`.
- Declared kernel dependency `com.apple.iokit.AppleARMIISAudio`.
- Declared kernel dependency `com.apple.iokit.IOAudio2Family`.
- Declared kernel dependency `com.apple.iokit.IOHIDFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### AppleSN012776Audio

- `IOClass` — `"AppleSN012776Amp"`
- `IOProviderClass` — `"AppleARMIICDevice"`
- `IONameMatch` — `["audio-control,sn012776"]`
- `observed_classes` — `["AppleSN012776Amp"]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
