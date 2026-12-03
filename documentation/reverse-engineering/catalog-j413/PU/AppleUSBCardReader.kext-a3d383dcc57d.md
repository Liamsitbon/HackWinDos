# AppleUSBCardReader.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleStorageDrivers.kext/Contents/PlugIns/AppleUSBCardReader.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleUSBCardReader`.
- Version: `564`.
- Declared executable: `AppleUSBCardReader`.
- Loaded kernel ID: no.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.iokit.IOPCIFamily`.
- Declared kernel dependency `com.apple.iokit.IOSCSIArchitectureModelFamily`.
- Declared kernel dependency `com.apple.iokit.IOSCSIBlockCommandsDevice`.
- Declared kernel dependency `com.apple.iokit.IOStorageFamily`.
- Declared kernel dependency `com.apple.iokit.IOUSBHostFamily`.
- Declared kernel dependency `com.apple.iokit.IOUSBMassStorageDriver`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.

### AppleSDCardReader

- `IOClass` — `"com_apple_driver_AppleUSBCardReaderSBC"`
- `IOProviderClass` — `"IOSCSILogicalUnitNub"`
- `observed_classes` — `[]`

### Apple_Internal_SD_Card_Reader_1_00

- `IOClass` — `"com_apple_driver_AppleUSBCardReaderUMC"`
- `IOProviderClass` — `"com_apple_driver_AppleUSBCardReaderDriverNub"`
- `observed_classes` — `[]`

### Apple_Internal_SD_Card_Reader_1_00_Driver_Nub

- `IOClass` — `"com_apple_driver_AppleUSBCardReaderDriverNub"`
- `IOProviderClass` — `"com_apple_driver_AppleUSBCardReaderInterfaceNub"`
- `observed_classes` — `[]`

### Apple_Internal_SD_Card_Reader_1_00_Interface_Nub

- `IOClass` — `"com_apple_driver_AppleUSBCardReaderInterfaceNub"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### Apple_Internal_SD_Card_Reader_2_00

- `IOClass` — `"com_apple_driver_AppleUSBCardReaderUMC"`
- `IOProviderClass` — `"com_apple_driver_AppleUSBCardReaderDriverNub"`
- `observed_classes` — `[]`

### Apple_Internal_SD_Card_Reader_2_00_Driver_Nub

- `IOClass` — `"com_apple_driver_AppleUSBCardReaderDriverNub"`
- `IOProviderClass` — `"com_apple_driver_AppleUSBCardReaderInterfaceNub"`
- `observed_classes` — `[]`

### Apple_Internal_SD_Card_Reader_2_00_Interface_Nub

- `IOClass` — `"com_apple_driver_AppleUSBCardReaderInterfaceNub"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### Apple_Internal_SD_Card_Reader_3_00

- `IOClass` — `"com_apple_driver_AppleUSBCardReaderUMC"`
- `IOProviderClass` — `"com_apple_driver_AppleUSBCardReaderDriverNub"`
- `observed_classes` — `[]`

### Apple_Internal_SD_Card_Reader_3_00_Driver_Nub

- `IOClass` — `"com_apple_driver_AppleUSBCardReaderDriverNub"`
- `IOProviderClass` — `"com_apple_driver_AppleUSBCardReaderInterfaceNub"`
- `observed_classes` — `[]`

### Apple_Internal_SD_Card_Reader_3_00_Interface_Nub

- `IOClass` — `"com_apple_driver_AppleUSBCardReaderInterfaceNub"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### Apple_Internal_SD_Card_Reader_4_00

- `IOClass` — `"com_apple_driver_AppleUSBCardReaderUMC"`
- `IOProviderClass` — `"com_apple_driver_AppleUSBCardReaderDriverNub"`
- `observed_classes` — `[]`

### Apple_Internal_SD_Card_Reader_4_00_Driver_Nub

- `IOClass` — `"com_apple_driver_AppleUSBCardReaderDriverNub"`
- `IOProviderClass` — `"com_apple_driver_AppleUSBCardReaderInterfaceNub"`
- `observed_classes` — `[]`

### Apple_Internal_SD_Card_Reader_4_00_Interface_Nub

- `IOClass` — `"com_apple_driver_AppleUSBCardReaderInterfaceNub"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### Apple_Internal_SD_Card_Reader_5_00

- `IOClass` — `"com_apple_driver_AppleUSBCardReaderUMC"`
- `IOProviderClass` — `"com_apple_driver_AppleUSBCardReaderDriverNub"`
- `observed_classes` — `[]`

### Apple_Internal_SD_Card_Reader_5_00_Driver_Nub

- `IOClass` — `"com_apple_driver_AppleUSBCardReaderDriverNub"`
- `IOProviderClass` — `"com_apple_driver_AppleUSBCardReaderInterfaceNub"`
- `observed_classes` — `[]`

### Apple_Internal_SD_Card_Reader_5_00_Interface_Nub

- `IOClass` — `"com_apple_driver_AppleUSBCardReaderInterfaceNub"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
