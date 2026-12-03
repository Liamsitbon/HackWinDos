# AppleUSBODD.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleStorageDrivers.kext/Contents/PlugIns/AppleUSBODD.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleUSBODD`.
- Version: `564`.
- Declared executable: `AppleUSBODD`.
- Loaded kernel ID: no.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.iokit.IOSCSIArchitectureModelFamily`.
- Declared kernel dependency `com.apple.iokit.IOSCSIMultimediaCommandsDevice`.
- Declared kernel dependency `com.apple.iokit.IOStorageFamily`.
- Declared kernel dependency `com.apple.iokit.IOUSBHostFamily`.
- Declared kernel dependency `com.apple.iokit.IOUSBMassStorageDriver`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.

### AppleUSBODD

- `IOClass` — `"com_apple_driver_AppleUSBODD"`
- `IOProviderClass` — `"IOUSBMassStorageDriverNub"`
- `observed_classes` — `[]`

### AppleUSBODDType05

- `IOClass` — `"com_apple_driver_AppleUSBODDType05"`
- `IOProviderClass` — `"IOSCSILogicalUnitNub"`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
