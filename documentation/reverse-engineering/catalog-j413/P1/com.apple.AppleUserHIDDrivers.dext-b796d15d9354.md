# com.apple.AppleUserHIDDrivers.dext

Priority **P1** · Built-in input, graphics and coprocessor transport.

Family **input**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/DriverExtensions/com.apple.AppleUserHIDDrivers.dext`.
- Component kind: `dext`.
- Bundle identifier: `com.apple.AppleUserHIDDrivers`.
- Version: `1`.
- Declared executable: `com.apple.AppleUserHIDDrivers`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Info.plist`.

## Dependencies and matching

No kernel dependency listed in the collected metadata.

### AppleDFR V1

- `IOClass` — `"AppleUserHIDEventService"`
- `IOProviderClass` — `"IOHIDInterface"`
- `IOUserClass` — `"AppleUserHIDEventDriver"`
- `observed_classes` — `["AppleUserHIDEventService"]`

### AppleDFR V2

- `IOClass` — `"AppleUserHIDEventService"`
- `IOProviderClass` — `"IOHIDInterface"`
- `IOUserClass` — `"AppleUserHIDEventDriver"`
- `observed_classes` — `["AppleUserHIDEventService"]`

### AppleTopCase Idle Policy Property Merge

- `IOClass` — `"IOHIDProviderPropertyMerger"`
- `IOProviderClass` — `"IOHIDDevice"`
- `IOPropertyMatchKeys` — `["Built-In", "ProductID", "VendorID"]`
- `observed_classes` — `[]`

### AppleTopCase Override USBHIDDriver - DM v2

- `IOClass` — `"AppleUserHIDDevice"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `IOUserClass` — `"AppleUserUSBHostHIDDevice"`
- `observed_classes` — `[]`

### AppleUSBKeyboard

- `IOClass` — `"AppleUserHIDDevice"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `IOUserClass` — `"AppleUserUSBHostHIDDevice"`
- `observed_classes` — `[]`

### AppleUserHIDEventDriver

- `IOClass` — `"AppleUserHIDEventService"`
- `IOProviderClass` — `"IOHIDInterface"`
- `IOUserClass` — `"AppleUserHIDEventDriver"`
- `observed_classes` — `["AppleUserHIDEventService"]`

### AppleUserUSBHostHIDDevice0

- `IOClass` — `"AppleUserHIDDevice"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `IOUserClass` — `"AppleUserUSBHostHIDDevice"`
- `observed_classes` — `[]`

### AppleUserUSBHostHIDDevice1

- `IOClass` — `"AppleUserHIDDevice"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `IOUserClass` — `"AppleUserUSBHostHIDDevice"`
- `observed_classes` — `[]`

### HID Keyboard Driver

- `IOClass` — `"AppleUserHIDEventService"`
- `IOProviderClass` — `"IOHIDInterface"`
- `IOUserClass` — `"AppleUserHIDEventDriver"`
- `observed_classes` — `["AppleUserHIDEventService"]`

### HID SensorEvent Driver

- `IOClass` — `"AppleUserHIDEventService"`
- `IOProviderClass` — `"IOHIDInterface"`
- `IOUserClass` — `"AppleUserHIDEventDriver"`
- `observed_classes` — `["AppleUserHIDEventService"]`

### HID SensorEvent Driver - Heart Rate

- `IOClass` — `"AppleUserHIDEventService"`
- `IOProviderClass` — `"IOHIDInterface"`
- `IOUserClass` — `"AppleUserHIDEventDriver"`
- `observed_classes` — `["AppleUserHIDEventService"]`

### HID SensorEvent Driver - Hinge Angle

- `IOClass` — `"AppleUserHIDEventService"`
- `IOProviderClass` — `"IOHIDInterface"`
- `IOUserClass` — `"AppleUserHIDEventDriver"`
- `observed_classes` — `["AppleUserHIDEventService"]`

### HID VendorEvent Driver

- `IOClass` — `"AppleUserHIDEventService"`
- `IOProviderClass` — `"IOHIDInterface"`
- `IOUserClass` — `"AppleUserHIDEventDriver"`
- `observed_classes` — `["AppleUserHIDEventService"]`

### Studio Display Disable Reset Property Merge

- `IOClass` — `"IOHIDProviderPropertyMerger"`
- `IOProviderClass` — `"IOUSBHostDevice"`
- `observed_classes` — `[]`

### USBHostFamily Override Generic Keyboard

- `IOClass` — `"AppleUserHIDDevice"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `IOUserClass` — `"AppleUserUSBHostHIDDevice"`
- `observed_classes` — `[]`

## Windows boundary

Confirm the DockChannel/MTP resources and startup sequence, parse real HID descriptors, then publish verified keyboard and touchpad reports through VHF.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
