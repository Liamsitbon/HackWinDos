# AppleCS42L83Audio.kext

Priority **P4** · Apple runtime, app components and alternatives without J413 evidence.

Family **unqualified-variant**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleEmbeddedAudio.kext/Contents/PlugIns/AppleCS42L83Audio.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleCS42L83Audio`.
- Version: `1020.2`.
- Declared executable: `AppleCS42L83Audio`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.driver.AppleCSEmbeddedAudio`.
- Declared kernel dependency `com.apple.driver.AppleEmbeddedAudio`.
- Declared kernel dependency `com.apple.driver.AppleIISController`.
- Declared kernel dependency `com.apple.driver.AppleSMC`.
- Declared kernel dependency `com.apple.iokit.AppleARMIISAudio`.
- Declared kernel dependency `com.apple.iokit.IOAudio2Family`.
- Declared kernel dependency `com.apple.iokit.IOHIDFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### AppleCS42L83Audio

- `IOClass` — `"AppleCS42L83Audio"`
- `IOProviderClass` — `"AppleARMIICDevice"`
- `IONameMatch` — `["audio-control,cs42l83"]`
- `observed_classes` — `[]`

## Windows boundary

Confirm board, chip and provider before assigning this inactive variant to the J413 hardware path.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
