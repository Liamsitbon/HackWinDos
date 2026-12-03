# IOUSBMassStorageDriver.kext

Priority **P0** · Windows boot and platform contracts.

Family **boot-usb**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/IOUSBMassStorageDriver.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.iokit.IOUSBMassStorageDriver`.
- Version: `283`.
- Declared executable: `IOUSBMassStorageDriver`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.iokit.IOPCIFamily`.
- Declared kernel dependency `com.apple.iokit.IOSCSIArchitectureModelFamily`.
- Declared kernel dependency `com.apple.iokit.IOStorageFamily`.
- Declared kernel dependency `com.apple.iokit.IOUSBHostFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.

### IOUSBMassStorageCBIDriverNub_0

- `IOClass` — `"IOUSBMassStorageCBIDriverNub"`
- `IOProviderClass` — `"IOUSBMassStorageInterfaceNub"`
- `observed_classes` — `[]`

### IOUSBMassStorageCBIDriverNub_1

- `IOClass` — `"IOUSBMassStorageCBIDriverNub"`
- `IOProviderClass` — `"IOUSBMassStorageInterfaceNub"`
- `observed_classes` — `[]`

### IOUSBMassStorageCBIDriver_0

- `IOClass` — `"IOUSBMassStorageCBIDriver"`
- `IOProviderClass` — `"IOUSBMassStorageCBIDriverNub"`
- `observed_classes` — `[]`

### IOUSBMassStorageCBIDriver_1

- `IOClass` — `"IOUSBMassStorageCBIDriver"`
- `IOProviderClass` — `"IOUSBMassStorageCBIDriverNub"`
- `observed_classes` — `[]`

### IOUSBMassStorageDriver

- `IOClass` — `"IOUSBMassStorageDriver"`
- `IOProviderClass` — `"IOUSBMassStorageDriverNub"`
- `observed_classes` — `[]`

### IOUSBMassStorageDriverNub

- `IOClass` — `"IOUSBMassStorageDriverNub"`
- `IOProviderClass` — `"IOUSBMassStorageInterfaceNub"`
- `observed_classes` — `[]`

### IOUSBMassStorageInterfaceNubMMC

- `IOClass` — `"IOUSBMassStorageInterfaceNub"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### IOUSBMassStorageInterfaceNubQIC-157

- `IOClass` — `"IOUSBMassStorageInterfaceNub"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### IOUSBMassStorageInterfaceNubRBC

- `IOClass` — `"IOUSBMassStorageInterfaceNub"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### IOUSBMassStorageInterfaceNubSCSI

- `IOClass` — `"IOUSBMassStorageInterfaceNub"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### IOUSBMassStorageInterfaceNubSFF-8070i

- `IOClass` — `"IOUSBMassStorageInterfaceNub"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### IOUSBMassStorageInterfaceNubUFI

- `IOClass` — `"IOUSBMassStorageInterfaceNub"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### IOUSBMassStorageResource

- `IOClass` — `"IOUSBMassStorageResource"`
- `IOProviderClass` — `"IOResources"`
- `observed_classes` — `["IOUSBMassStorageResource"]`

### IOUSBMassStorageUASDriver

- `IOClass` — `"IOUSBMassStorageUASDriver"`
- `IOProviderClass` — `"IOUSBMassStorageDriverNub"`
- `observed_classes` — `[]`

### IOUSBMassStorageUFIDriver

- `IOClass` — `"IOUSBMassStorageUFIDriver"`
- `IOProviderClass` — `"IOUSBMassStorageCBIDriverNub"`
- `observed_classes` — `[]`

## Windows boundary

UEFI xHCI and storage discovery first. Windows inbox xHCI, hub, storage and HID require a compatible runtime handoff.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
