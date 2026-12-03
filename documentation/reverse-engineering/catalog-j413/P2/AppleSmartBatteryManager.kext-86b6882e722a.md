# AppleSmartBatteryManager.kext

Priority **P2** · Filesystem access and daily-use hardware.

Family **power-thermal**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleSmartBatteryManager.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleSmartBatteryManager`.
- Version: `161.0.0`.
- Declared executable: `AppleSmartBatteryManager`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleAuthCP`.
- Declared kernel dependency `com.apple.driver.AppleSMC`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### AppleSmartBatteryManager

- `IOClass` — `"AppleSmartBatteryManager"`
- `IOProviderClass` — `"AppleSMC"`
- `observed_classes` — `["AppleSmartBatteryManager"]`

## Windows boundary

Confirm SMC and PMGR ownership, thermal limits and allowed battery telemetry. Qualify read-only status before power state changes.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
