# AppleBluetoothHIDMouse.kext

Priority **P2** · Filesystem access and daily-use hardware.

Family **network-radio**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleHIDMouse.kext/Contents/PlugIns/AppleBluetoothHIDMouse.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleBluetoothHIDMouse`.
- Version: `199`.
- Declared executable: `AppleBluetoothHIDMouse`.
- Loaded kernel ID: no.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleHIDMouse`.
- Declared kernel dependency `com.apple.driver.IOBluetoothHIDDriver`.
- Declared kernel dependency `com.apple.iokit.IOHIDFamily`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.

### Wireless Mouse 2004

- `IOClass` — `"IOAppleBluetoothHIDDriver"`
- `IOProviderClass` — `"IOBluetoothL2CAPChannel"`
- `observed_classes` — `[]`

### Wireless Mouse 2007

- `IOClass` — `"AppleBluetoothHIDMouse"`
- `IOProviderClass` — `"IOBluetoothL2CAPChannel"`
- `observed_classes` — `[]`

### Wireless Mouse 2007 Accel

- `IOClass` — `"IOHIDEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

## Windows boundary

Verify the attached device and firmware before choosing WiFiCx, NDIS/NetAdapterCx or Bluetooth HCI.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
