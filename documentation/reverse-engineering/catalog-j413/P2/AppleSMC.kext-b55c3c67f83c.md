# AppleSMC.kext

Priority **P2** · Filesystem access and daily-use hardware.

Family **power-thermal**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleSMC.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleSMC`.
- Version: `3.1.9`.
- Declared executable: `AppleSMC`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.watchdog`.
- Declared kernel dependency `com.apple.iokit.IOACPIFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### AppleSMC

- `IOClass` — `"AppleSMC"`
- `IOProviderClass` — `"IOACPIPlatformDevice"`
- `IONameMatch` — `"APP0001"`
- `observed_classes` — `[]`

## Windows boundary

Confirm SMC and PMGR ownership, thermal limits and allowed battery telemetry. Qualify read-only status before power state changes.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
