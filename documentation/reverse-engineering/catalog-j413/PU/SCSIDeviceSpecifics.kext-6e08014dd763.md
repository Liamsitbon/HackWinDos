# SCSIDeviceSpecifics.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleStorageDrivers.kext/Contents/PlugIns/SCSIDeviceSpecifics.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.SCSIDeviceSpecifics`.
- Version: `564`.
- Declared executable: `unavailable`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.iokit.IOSCSIBlockCommandsDevice`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.

### ASM236XSeries

- `IOClass` — `"IOSCSIPeripheralDeviceType00"`
- `IOProviderClass` — `"IOSCSIPeripheralDeviceNub"`
- `observed_classes` — `[]`

### CalDigitTuffNano

- `IOClass` — `"IOSCSIPeripheralDeviceType00"`
- `IOProviderClass` — `"IOSCSIPeripheralDeviceNub"`
- `observed_classes` — `[]`

### CrucialX6

- `IOClass` — `"IOSCSIPeripheralDeviceType00"`
- `IOProviderClass` — `"IOSCSIPeripheralDeviceNub"`
- `observed_classes` — `[]`

### G-DRIVE-Mobile-USBC

- `IOClass` — `"IOSCSIPeripheralDeviceType00"`
- `IOProviderClass` — `"IOSCSIPeripheralDeviceNub"`
- `observed_classes` — `[]`

### G-DRIVE-SES_Device

- `IOClass` — `"IOSCSIPeripheralDeviceType00"`
- `IOProviderClass` — `"IOSCSIPeripheralDeviceNub"`
- `observed_classes` — `[]`

### LaCieMobileSSD

- `IOClass` — `"IOSCSIPeripheralDeviceType00"`
- `IOProviderClass` — `"IOSCSIPeripheralDeviceNub"`
- `observed_classes` — `[]`

### Minipro

- `IOClass` — `"IOSCSIPeripheralDeviceType00"`
- `IOProviderClass` — `"IOSCSIPeripheralDeviceNub"`
- `observed_classes` — `[]`

### OWCEnvoyProUSBC

- `IOClass` — `"IOSCSIPeripheralDeviceType00"`
- `IOProviderClass` — `"IOSCSIPeripheralDeviceNub"`
- `observed_classes` — `[]`

### PromisePegasus2UnmapSupport_M4

- `IOClass` — `"IOSCSIPeripheralDeviceType00"`
- `IOProviderClass` — `"IOSCSIPeripheralDeviceNub"`
- `observed_classes` — `[]`

### PromisePegasus2UnmapSupport_R4

- `IOClass` — `"IOSCSIPeripheralDeviceType00"`
- `IOProviderClass` — `"IOSCSIPeripheralDeviceNub"`
- `observed_classes` — `[]`

### PromisePegasus2UnmapSupport_R6

- `IOClass` — `"IOSCSIPeripheralDeviceType00"`
- `IOProviderClass` — `"IOSCSIPeripheralDeviceNub"`
- `observed_classes` — `[]`

### PromisePegasus2UnmapSupport_R8

- `IOClass` — `"IOSCSIPeripheralDeviceType00"`
- `IOProviderClass` — `"IOSCSIPeripheralDeviceNub"`
- `observed_classes` — `[]`

### PromisePegasus3UnmapSupport_R4

- `IOClass` — `"IOSCSIPeripheralDeviceType00"`
- `IOProviderClass` — `"IOSCSIPeripheralDeviceNub"`
- `observed_classes` — `[]`

### PromisePegasus3UnmapSupport_R6

- `IOClass` — `"IOSCSIPeripheralDeviceType00"`
- `IOProviderClass` — `"IOSCSIPeripheralDeviceNub"`
- `observed_classes` — `[]`

### PromisePegasus3UnmapSupport_R8

- `IOClass` — `"IOSCSIPeripheralDeviceType00"`
- `IOProviderClass` — `"IOSCSIPeripheralDeviceNub"`
- `observed_classes` — `[]`

### SamsungT5

- `IOClass` — `"IOSCSIPeripheralDeviceType00"`
- `IOProviderClass` — `"IOSCSIPeripheralDeviceNub"`
- `observed_classes` — `[]`

### SeagateFireCudaSSD

- `IOClass` — `"IOSCSIPeripheralDeviceType00"`
- `IOProviderClass` — `"IOSCSIPeripheralDeviceNub"`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
