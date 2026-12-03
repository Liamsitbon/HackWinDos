# WriteProtectedMediaDriver.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleStorageDrivers.kext/Contents/PlugIns/WriteProtectedMediaDriver.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.WriteProtectedMediaDriver`.
- Version: `564`.
- Declared executable: `WriteProtectedMediaDriver`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.iokit.IOSCSIArchitectureModelFamily`.
- Declared kernel dependency `com.apple.iokit.IOSCSIBlockCommandsDevice`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.

### AppleAgateQUSBHardDrive

- `IOClass` — `"com_apple_driver_WriteProtectedMediaDriver"`
- `IOProviderClass` — `"IOSCSIPeripheralDeviceNub"`
- `observed_classes` — `[]`

### AppleLSIMegaRAID

- `IOClass` — `"com_apple_driver_WriteProtectedMediaDriver"`
- `IOProviderClass` — `"IOSCSIPeripheralDeviceNub"`
- `observed_classes` — `[]`

### ApplePanasonicSDCardReader

- `IOClass` — `"com_apple_driver_WriteProtectedMediaDriver"`
- `IOProviderClass` — `"IOSCSIPeripheralDeviceNub"`
- `observed_classes` — `[]`

### AppleSamsungSPH_A900_1

- `IOClass` — `"com_apple_driver_WriteProtectedMediaDriver"`
- `IOProviderClass` — `"IOSCSIPeripheralDeviceNub"`
- `observed_classes` — `[]`

### AppleSamsungSPH_A900_2

- `IOClass` — `"com_apple_driver_WriteProtectedMediaDriver"`
- `IOProviderClass` — `"IOSCSIPeripheralDeviceNub"`
- `observed_classes` — `[]`

### AppleSanDiskCruzer_21510

- `IOClass` — `"com_apple_driver_WriteProtectedMediaDriver"`
- `IOProviderClass` — `"IOSCSIPeripheralDeviceNub"`
- `observed_classes` — `[]`

### com_apple_driver_LogitechLMC64UD

- `IOClass` — `"com_apple_driver_WriteProtectedMediaDriver"`
- `IOProviderClass` — `"IOSCSIPeripheralDeviceNub"`
- `observed_classes` — `[]`

### com_apple_driver_LogitechLMC64_UD

- `IOClass` — `"com_apple_driver_WriteProtectedMediaDriver"`
- `IOProviderClass` — `"IOSCSIPeripheralDeviceNub"`
- `observed_classes` — `[]`

### com_apple_driver_SonyDSCCameraDriver

- `IOClass` — `"com_apple_driver_WriteProtectedMediaDriver"`
- `IOProviderClass` — `"IOSCSIPeripheralDeviceNub"`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
