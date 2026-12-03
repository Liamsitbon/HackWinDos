# AppleBluetoothRemote.kext

Priority **P2** · Filesystem access and daily-use hardware.

Family **network-radio**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleBluetoothRemote.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleBluetoothRemote`.
- Version: `1020.1`.
- Declared executable: `AppleBluetoothRemote`.
- Loaded kernel ID: no.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleMultitouchDriver`.
- Declared kernel dependency `com.apple.iokit.IOHIDFamily`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.

### AppleEmbeddedBluetoothAudio

- `IOClass` — `"AppleEmbeddedBluetoothAudio"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### AppleEmbeddedBluetoothButtons

- `IOClass` — `"AppleEmbeddedBluetoothButtons"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### AppleEmbeddedBluetoothDeviceManagement

- `IOClass` — `"AppleEmbeddedBluetoothDeviceManagement"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### AppleEmbeddedBluetoothInfrared

- `IOClass` — `"AppleEmbeddedBluetoothInfrared"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### AppleEmbeddedBluetoothProximity

- `IOClass` — `"AppleEmbeddedBluetoothProximity"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### AppleEmbeddedBluetoothRadio

- `IOClass` — `"AppleEmbeddedBluetoothRadio"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### AppleEmbeddedBluetoothSensors

- `IOClass` — `"AppleEmbeddedBluetoothSensors"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### AppleEmbeddedBluetoothTouch

- `IOClass` — `"AppleEmbeddedBluetoothTouch"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

## Windows boundary

Verify the attached device and firmware before choosing WiFiCx, NDIS/NetAdapterCx or Bluetooth HCI.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
