# AppleUSBTDM.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleStorageDrivers.kext/Contents/PlugIns/AppleUSBTDM.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleUSBTDM`.
- Version: `564`.
- Declared executable: `AppleUSBTDM`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleMobileFileIntegrity`.
- Declared kernel dependency `com.apple.iokit.IOSCSIArchitectureModelFamily`.
- Declared kernel dependency `com.apple.iokit.IOSCSIBlockCommandsDevice`.
- Declared kernel dependency `com.apple.iokit.IOStorageFamily`.
- Declared kernel dependency `com.apple.iokit.IOUSBHostFamily`.
- Declared kernel dependency `com.apple.iokit.IOUSBMassStorageDriver`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### AppleTDMAKS

- `IOClass` — `"AppleTDMAKSDriver"`
- `IOProviderClass` — `"IOSCSIPeripheralDeviceNub"`
- `observed_classes` — `[]`

### AppleTDMAKSServices

- `IOClass` — `"AppleTDMAKSServices"`
- `IOProviderClass` — `"AppleTDMAKSDriver"`
- `observed_classes` — `[]`

### AppleTDMControlLUN

- `IOClass` — `"AppleTDMControlLUN"`
- `IOProviderClass` — `"IOSCSIPeripheralDeviceNub"`
- `observed_classes` — `[]`

### AppleTDMEffaceableLUN

- `IOClass` — `"AppleTDMEffaceableNORDriver"`
- `IOProviderClass` — `"IOSCSIPeripheralDeviceNub"`
- `observed_classes` — `[]`

### AppleTDMType00_Mk1

- `IOClass` — `"AppleTDMType00"`
- `IOProviderClass` — `"IOSCSILogicalUnitNub"`
- `observed_classes` — `[]`

### AppleTDMType00_Mk2

- `IOClass` — `"AppleTDMType00"`
- `IOProviderClass` — `"IOSCSIHierarchicalLogicalUnit"`
- `observed_classes` — `[]`

### AppleUSBTDMMassStorage_Lifeboat

- `IOClass` — `"AppleUSBTDMMassStorageClass"`
- `IOProviderClass` — `"IOUSBMassStorageDriverNub"`
- `observed_classes` — `[]`

### AppleUSBTDMMassStorage_Mk1

- `IOClass` — `"AppleUSBTDMMassStorageClass"`
- `IOProviderClass` — `"IOUSBMassStorageDriverNub"`
- `observed_classes` — `[]`

### AppleUSBTDM_AR_DenyGen2

- `IOClass` — `"AppleUSBHostMergeProperties"`
- `IOProviderClass` — `"IOUSBHostDevice"`
- `observed_classes` — `[]`

### AppleUSBTDM_TR_DenyGen2

- `IOClass` — `"AppleUSBHostMergeProperties"`
- `IOProviderClass` — `"IOUSBHostDevice"`
- `observed_classes` — `[]`

### IOUSBMassStorageDriverNub_TDM_Personality

- `IOClass` — `"IOUSBMassStorageDriverNub"`
- `IOProviderClass` — `"IOUSBMassStorageInterfaceNub"`
- `observed_classes` — `[]`

### IOUSBMassStorageInterfaceNub_TDM_Personality

- `IOClass` — `"IOUSBMassStorageInterfaceNub"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
