# AppleParavirtGPUIOGPUFamily.kext

Priority **P4** · Apple runtime, app components and alternatives without J413 evidence.

Family **unqualified-variant**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleParavirtGPUIOGPUFamily.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleParavirtGPUIOGPUFamily`.
- Version: `15.0.0`.
- Declared executable: `AppleParavirtGPUIOGPUFamily`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.iokit.AppleParavirtIOSurface`.
- Declared kernel dependency `com.apple.iokit.IOAVFamily`.
- Declared kernel dependency `com.apple.iokit.IOGPUFamily`.
- Declared kernel dependency `com.apple.iokit.IOMobileGraphicsFamily`.
- Declared kernel dependency `com.apple.iokit.IOSurface`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.

### AppleParavirtGPUARM

- `IOClass` — `"AppleParavirtGPU"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"paravirtualizedgraphics,gpu"`
- `observed_classes` — `[]`

## Windows boundary

Confirm board, chip and provider before assigning this inactive variant to the J413 hardware path.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
