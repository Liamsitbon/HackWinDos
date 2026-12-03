# AppleConvergedIPCOLYBTControl.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleConvergedIPCOLYBTControl.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleConvergedIPCOLYBTControl`.
- Version: `1`.
- Declared executable: `AppleConvergedIPCOLYBTControl`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleBluetoothDebugService`.
- Declared kernel dependency `com.apple.driver.AppleConvergedPCI`.
- Declared kernel dependency `com.apple.iokit.IOSkywalkFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.

### AppleConvergedIPCOLYBTControl

- `IOClass` — `"AppleConvergedIPCOLYBTControl"`
- `IOProviderClass` — `"AppleBluetoothModule"`
- `observed_classes` — `["AppleConvergedIPCOLYBTControl"]`

### AppleConvergedIPCOLYBTCoreDumpProvider

- `IOClass` — `"AppleConvergedIPCOLYBTCoreDumpProvider"`
- `IOProviderClass` — `"AppleConvergedIPCOLYBTControl"`
- `observed_classes` — `["AppleConvergedIPCOLYBTCoreDumpProvider"]`

### AppleConvergedIPCOLYBTLogProvider

- `IOClass` — `"AppleConvergedIPCOLYBTLogProvider"`
- `IOProviderClass` — `"AppleConvergedIPCRTIInterface"`
- `observed_classes` — `["AppleConvergedIPCOLYBTLogProvider"]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
