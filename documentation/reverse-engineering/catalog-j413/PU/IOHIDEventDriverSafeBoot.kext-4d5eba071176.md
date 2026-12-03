# IOHIDEventDriverSafeBoot.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/IOHIDFamily.kext/Contents/PlugIns/IOHIDEventDriverSafeBoot.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.iokit.IOHIDEventDriverSafeBoot`.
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

### HID Built-In Orientation Driver

- `IOClass` — `"IOHIDEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `IOPropertyMatchKeys` — `["Built-In"]`
- `observed_classes` — `[]`

### HID Pointing Shim Driver

- `IOClass` — `"IOHIDEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### HID Pointing/Consumer/System Control Driver

- `IOClass` — `"IOHIDEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### HID Repair Event Driver

- `IOClass` — `"IOHIDEventRepairDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### HID SensorEvent Driver

- `IOClass` — `"IOHIDEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### HID SensorEvent Driver - Apple Crane Driver

- `IOClass` — `"IOHIDEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `IOPropertyMatchKeys` — `["Built-In"]`
- `observed_classes` — `[]`

### HID SensorEvent Driver - Heart Rate

- `IOClass` — `"IOHIDEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### HID SensorEvent Driver - Hinge Angle

- `IOClass` — `"IOHIDEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `IOPropertyMatchKeys` — `["Built-In"]`
- `observed_classes` — `[]`

### HID VendorEvent Driver

- `IOClass` — `"IOHIDEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### VMWare Legacy Work-around

- `IOClass` — `"IOHIDEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
