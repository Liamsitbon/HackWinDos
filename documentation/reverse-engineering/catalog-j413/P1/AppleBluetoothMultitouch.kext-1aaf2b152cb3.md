# AppleBluetoothMultitouch.kext

Priority **P1** · Built-in input, graphics and coprocessor transport.

Family **input**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleBluetoothMultitouch.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleBluetoothMultitouch`.
- Version: `106`.
- Declared executable: `AppleBluetoothMultitouch`.
- Loaded kernel ID: no.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleMultitouchDriver`.
- Declared kernel dependency `com.apple.driver.IOBluetoothHIDDriver`.
- Declared kernel dependency `com.apple.iokit.IOBluetoothFamily`.
- Declared kernel dependency `com.apple.iokit.IOHIDFamily`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.

### BNBMouseDeviceDriver

- `IOClass` — `"BNBMouseDevice"`
- `IOProviderClass` — `"IOBluetoothL2CAPChannel"`
- `observed_classes` — `[]`

### BNBMouseDeviceDriver 2011

- `IOClass` — `"BNBMouseDevice"`
- `IOProviderClass` — `"IOBluetoothL2CAPChannel"`
- `observed_classes` — `[]`

### BNBMouseEventDriver

- `IOClass` — `"AppleMultitouchHIDEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### BNBMouseEventDriver 2011

- `IOClass` — `"AppleMultitouchHIDEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### BNBTrackpadDriver

- `IOClass` — `"BNBTrackpadDevice"`
- `IOProviderClass` — `"IOBluetoothL2CAPChannel"`
- `observed_classes` — `[]`

### BNBTrackpadEventDriver

- `IOClass` — `"AppleMultitouchHIDEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

## Windows boundary

Confirm the DockChannel/MTP resources and startup sequence, parse real HID descriptors, then publish verified keyboard and touchpad reports through VHF.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
