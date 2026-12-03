# AppleUSBHostMergeProperties.kext

Priority **P0** · Windows boot and platform contracts.

Family **boot-usb**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/IOUSBHostFamily.kext/Contents/PlugIns/AppleUSBHostMergeProperties.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleUSBHostMergeProperties`.
- Version: `1.2`.
- Declared executable: `AppleUSBHostMergeProperties`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.private`.

### AnkerUsbPowerSinkCapability-3000

- `IOClass` — `"AppleUSBHostMergeProperties"`
- `IOProviderClass` — `"IOUSBHostDevice"`
- `observed_classes` — `[]`

### Apple 0x9226-7 Device

- `IOClass` — `"AppleUSBHostMergeProperties"`
- `IOProviderClass` — `"IOUSBDevice"`
- `observed_classes` — `[]`

### Apple 0x9226-7 Interface

- `IOClass` — `"AppleUSBHostMergeProperties"`
- `IOProviderClass` — `"IOUSBInterface"`
- `observed_classes` — `[]`

### Apple Acrylic Keyboard

- `IOClass` — `"AppleUSBHostMergeProperties"`
- `IOProviderClass` — `"IOUSBInterface"`
- `observed_classes` — `[]`

### Apple LED Display Audio Device

- `IOClass` — `"AppleUSBHostMergeProperties"`
- `IOProviderClass` — `"IOUSBDevice"`
- `observed_classes` — `[]`

### Apple Studio Display

- `IOClass` — `"AppleUSBHostMergeProperties"`
- `IOProviderClass` — `"IOUSBHostDevice"`
- `observed_classes` — `[]`

### Apple WS Device

- `IOClass` — `"AppleUSBHostMergeProperties"`
- `IOProviderClass` — `"IOUSBDevice"`
- `observed_classes` — `[]`

### Apple WS Interface

- `IOClass` — `"AppleUSBHostMergeProperties"`
- `IOProviderClass` — `"IOUSBInterface"`
- `observed_classes` — `[]`

### AppleUsbPowerSinkCapability-1000

- `IOClass` — `"AppleUSBHostMergeProperties"`
- `IOProviderClass` — `"IOUSBHostDevice"`
- `observed_classes` — `[]`

### AppleUsbPowerSinkCapability-1300

- `IOClass` — `"AppleUSBHostMergeProperties"`
- `IOProviderClass` — `"IOUSBHostDevice"`
- `observed_classes` — `[]`

### AppleUsbPowerSinkCapability-1500

- `IOClass` — `"AppleUSBHostMergeProperties"`
- `IOProviderClass` — `"IOUSBHostDevice"`
- `observed_classes` — `[]`

### AppleUsbPowerSinkCapability-2100

- `IOClass` — `"AppleUSBHostMergeProperties"`
- `IOProviderClass` — `"IOUSBHostDevice"`
- `observed_classes` — `[]`

### AppleUsbPowerSinkCapability-2400

- `IOClass` — `"AppleUSBHostMergeProperties"`
- `IOProviderClass` — `"IOUSBHostDevice"`
- `observed_classes` — `[]`

### AppleUsbPowerSinkCapability-3000

- `IOClass` — `"AppleUSBHostMergeProperties"`
- `IOProviderClass` — `"IOUSBHostDevice"`
- `observed_classes` — `[]`

### AppleUsbPowerSinkCapability-500

- `IOClass` — `"AppleUSBHostMergeProperties"`
- `IOProviderClass` — `"IOUSBHostDevice"`
- `observed_classes` — `[]`

### AppleUsbPowerSinkCapability-700

- `IOClass` — `"AppleUSBHostMergeProperties"`
- `IOProviderClass` — `"IOUSBHostDevice"`
- `observed_classes` — `[]`

### AppleUsbPowerSinkCapability-800

- `IOClass` — `"AppleUSBHostMergeProperties"`
- `IOProviderClass` — `"IOUSBHostDevice"`
- `observed_classes` — `[]`

### BelkinUsbPowerSinkCapability-1500

- `IOClass` — `"AppleUSBHostMergeProperties"`
- `IOProviderClass` — `"IOUSBHostDevice"`
- `observed_classes` — `[]`

### DisplayiSight - 0x219

- `IOClass` — `"AppleUSBHostMergeProperties"`
- `IOProviderClass` — `"IOUSBDevice"`
- `observed_classes` — `[]`

### Lightning Digital AV Adapter

- `IOClass` — `"AppleUSBHostMergeProperties"`
- `IOProviderClass` — `"IOUSBDevice"`
- `observed_classes` — `[]`

### Lightning VGA Adapter

- `IOClass` — `"AppleUSBHostMergeProperties"`
- `IOProviderClass` — `"IOUSBDevice"`
- `observed_classes` — `[]`

### Linksys USB3GIGV1

- `IOClass` — `"AppleUSBHostMergeProperties"`
- `IOProviderClass` — `"IOUSBHostDevice"`
- `observed_classes` — `[]`

### LogitechUsbPowerSinkCapability-2400

- `IOClass` — `"AppleUSBHostMergeProperties"`
- `IOProviderClass` — `"IOUSBHostDevice"`
- `observed_classes` — `[]`

### Moshi USB 10/100/1000 LAN

- `IOClass` — `"AppleUSBHostMergeProperties"`
- `IOProviderClass` — `"IOUSBHostDevice"`
- `observed_classes` — `[]`

### SIXAXIS controller

- `IOClass` — `"AppleUSBHostMergeProperties"`
- `IOProviderClass` — `"IOUSBInterface"`
- `observed_classes` — `[]`

### eLicenser Enable Data Toggle Reset

- `IOClass` — `"AppleUSBHostMergeProperties"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### iPhoneUsbPowerSinkCapability-1000

- `IOClass` — `"AppleUSBHostMergeProperties"`
- `IOProviderClass` — `"IOUSBHostDevice"`
- `observed_classes` — `[]`

### iPhoneUsbPowerSinkCapability-2400

- `IOClass` — `"AppleUSBHostMergeProperties"`
- `IOProviderClass` — `"IOUSBHostDevice"`
- `observed_classes` — `[]`

### iPod

- `IOClass` — `"AppleUSBHostMergeProperties"`
- `IOProviderClass` — `"IOUSBHostDevice"`
- `observed_classes` — `[]`

## Windows boundary

UEFI xHCI and storage discovery first. Windows inbox xHCI, hub, storage and HID require a compatible runtime handoff.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
