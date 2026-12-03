# IOHIDEventDriver.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/IOHIDFamily.kext/Contents/PlugIns/IOHIDEventDriver.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.iokit.IOHIDEventDriver`.
- Version: `2.0.0`.
- Declared executable: `unavailable`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.iokit.IOHIDFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### BLE Trackable Accessory

- `IOClass` — `"IOHIDEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `IOPropertyMatchKeys` — `["IsSpatialBluetoothHID"]`
- `observed_classes` — `[]`

### HID Accel IOFastPath

- `IOClass` — `"IOFastPathHIDAccelService"`
- `IOProviderClass` — `"IOHIDEventService"`
- `IOPropertyMatchKeys` — `["SupportsAccelEvents", "SupportsIOFastPath"]`
- `observed_classes` — `[]`

### HID Button IOFastPath

- `IOClass` — `"IOFastPathHIDButtonService"`
- `IOProviderClass` — `"IOHIDEventService"`
- `IOPropertyMatchKeys` — `["SupportsButtonEvents", "SupportsIOFastPath"]`
- `observed_classes` — `[]`

### HID Buttons

- `IOClass` — `"IOHIDEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### HID Fast Path

- `IOClass` — `"IOHIDEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `IOPropertyMatchKeys` — `["SupportsIOFastPath"]`
- `observed_classes` — `[]`

### HID Gyro IOFastPath

- `IOClass` — `"IOFastPathHIDGyroService"`
- `IOProviderClass` — `"IOHIDEventService"`
- `IOPropertyMatchKeys` — `["SupportsGyroEvents", "SupportsIOFastPath"]`
- `observed_classes` — `[]`

### HID Keyboard Driver

- `IOClass` — `"IOHIDEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### HID LED Constellation IOFastPath

- `IOClass` — `"IOFastPathHIDLEDService"`
- `IOProviderClass` — `"IOHIDEventService"`
- `IOPropertyMatchKeys` — `["SupportsIOFastPath", "SupportsLEDConstellation"]`
- `observed_classes` — `[]`

### HID Sensor

- `IOClass` — `"IOHIDEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### Peppy Touch Display

- `IOClass` — `"IOHIDEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### Topological HID Driver

- `IOClass` — `"IOHIDComplexEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `IOPropertyMatchKeys` — `["SupportsHIDInputTopology"]`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
