# iPodSBCDriver.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/iPodDriver.kext/Contents/PlugIns/iPodSBCDriver.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.iPodSBCDriver`.
- Version: `1.7.1`.
- Declared executable: `iPodSBCDriver`.
- Loaded kernel ID: no.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.iokit.IOSCSIArchitectureModelFamily`.
- Declared kernel dependency `com.apple.iokit.IOSCSIBlockCommandsDevice`.
- Declared kernel dependency `com.apple.iokit.IOStorageFamily`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.

### iPodDriverIniter

- `IOClass` — `"SCSITaskUserClientIniter"`
- `IOProviderClass` — `"com_apple_driver_iPodSBCNub"`
- `observed_classes` — `[]`

### iPodSBCDriver

- `IOClass` — `"com_apple_driver_iPodSBC"`
- `IOProviderClass` — `"IOSCSIPeripheralDeviceNub"`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
