# AppleIOPADMAStream.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleIOPADMAStream.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleIOPADMAStream`.
- Version: `400.12`.
- Declared executable: `AppleIOPADMAStream`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.driver.AppleAudioClockLibs`.
- Declared kernel dependency `com.apple.driver.AppleEmbeddedAudioLibs`.
- Declared kernel dependency `com.apple.driver.AppleIISController`.
- Declared kernel dependency `com.apple.driver.AudioDMAFamily`.
- Declared kernel dependency `com.apple.iokit.IOPAudioDriverFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### AppleIOPADMAStream

- `IOClass` — `"AppleIOPADMAStream"`
- `IOProviderClass` — `"IOPAudioNode"`
- `IONameMatch` — `["iop-adma-stream,mca", "iop-adma-stream,leap", "iop-adma-stream,sense", "iop-adma-stream,aspen"]`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
