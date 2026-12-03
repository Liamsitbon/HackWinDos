# IOBluetoothHIDDriver.kext

Priority **P2** · Filesystem access and daily-use hardware.

Family **network-radio**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/IOBluetoothHIDDriver.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.IOBluetoothHIDDriver`.
- Version: `9.0.0`.
- Declared executable: `IOBluetoothHIDDriver`.
- Loaded kernel ID: no.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.iokit.IOBluetoothFamily`.
- Declared kernel dependency `com.apple.iokit.IOHIDFamily`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.

### IOBluetoothGamepadHIDDriver

- `IOClass` — `"IOBluetoothGamepadHIDDriver"`
- `IOProviderClass` — `"IOBluetoothL2CAPChannel"`
- `observed_classes` — `[]`

### IOBluetoothHIDDriver

- `IOClass` — `"IOBluetoothHIDDriver"`
- `IOProviderClass` — `"IOBluetoothL2CAPChannel"`
- `observed_classes` — `[]`

### Microsoft Wireless Laser Mouse 8000

- `IOClass` — `"IOBluetoothHIDDriver"`
- `IOProviderClass` — `"IOBluetoothL2CAPChannel"`
- `observed_classes` — `[]`

### R-net Bluetooth Mouse Module

- `IOClass` — `"IOBluetoothHIDDriver"`
- `IOProviderClass` — `"IOBluetoothL2CAPChannel"`
- `observed_classes` — `[]`

## Windows boundary

Verify the attached device and firmware before choosing WiFiCx, NDIS/NetAdapterCx or Bluetooth HCI.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
