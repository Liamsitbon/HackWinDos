# AGDCBacklightControl.kext

Priority **P4** · Apple runtime, app components and alternatives without J413 evidence.

Family **unqualified-variant**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleGraphicsControl.kext/Contents/PlugIns/AGDCBacklightControl.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AGDCBacklightControl`.
- Version: `8.1.12`.
- Declared executable: `AGDCBacklightControl`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.AppleGraphicsDeviceControl`.
- Declared kernel dependency `com.apple.driver.AppleBacklightExpert`.
- Declared kernel dependency `com.apple.iokit.IOACPIFamily`.
- Declared kernel dependency `com.apple.iokit.IOGraphicsFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### AGDCBL

- `IOClass` — `"AGDCBacklightControl"`
- `IOProviderClass` — `"IOACPIPlatformDevice"`
- `IONameMatch` — `"backlight"`
- `observed_classes` — `[]`

## Windows boundary

Confirm board, chip and provider before assigning this inactive variant to the J413 hardware path.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
