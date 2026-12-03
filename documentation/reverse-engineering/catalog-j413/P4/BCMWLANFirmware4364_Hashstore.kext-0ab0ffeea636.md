# BCMWLANFirmware4364_Hashstore.kext

Priority **P4** · Apple runtime, app components and alternatives without J413 evidence.

Family **unqualified-variant**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/BCMWLANFirmware4364_Hashstore.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.BCMWLANFirmware4364.Hashstore`.
- Version: `1`.
- Declared executable: `BCMWLANFirmware4364_Hashstore`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.IOImageLoader`.
- Declared kernel dependency `com.apple.driver.corecapture`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.

### BCMWLANFirmware 4364 Hashstore

- `IOClass` — `"BCMWLANFirmware4364_Hashstore"`
- `IOProviderClass` — `"IOImageLoader"`
- `IOPropertyMatchKeys` — `["consumer-id"]`
- `observed_classes` — `[]`

## Windows boundary

Confirm board, chip and provider before assigning this inactive variant to the J413 hardware path.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
