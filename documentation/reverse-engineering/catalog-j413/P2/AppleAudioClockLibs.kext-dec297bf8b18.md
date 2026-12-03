# AppleAudioClockLibs.kext

Priority **P2** · Filesystem access and daily-use hardware.

Family **audio**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleAudioClockLibs.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleAudioClockLibs`.
- Version: `600.6`.
- Declared executable: `AppleAudioClockLibs`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

## Windows boundary

Verify AOP, MCA, codec and amp transport. Separate capture, headphones and speakers. Speaker playback requires hardware protection.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
