# AppleTopCaseHIDEventDriver.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleTopCase.kext/Contents/PlugIns/AppleTopCaseHIDEventDriver.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleTopCaseHIDEventDriver`.
- Version: `1020.1`.
- Declared executable: `AppleTopCaseHIDEventDriver`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleInputDeviceSupport`.
- Declared kernel dependency `com.apple.driver.AppleMultitouchDriver`.
- Declared kernel dependency `com.apple.iokit.IOHIDFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.

### DM - USB/SPI - Embedded

- `IOClass` — `"AppleDeviceManagementHIDEventService"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `["AppleDeviceManagementHIDEventService"]`

### Extended Keyboard DM - BT - External

- `IOClass` — `"AppleDeviceManagementHIDEventService"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `["AppleDeviceManagementHIDEventService"]`

### Extended Keyboard DM - USB - External

- `IOClass` — `"AppleDeviceManagementHIDEventService"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `["AppleDeviceManagementHIDEventService"]`

### Extended Keyboard Gen 2 - BT - External

- `IOClass` — `"AppleHIDKeyboardEventDriverV2"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `["AppleHIDKeyboardEventDriverV2"]`

### Extended Keyboard Gen 2 - USB - External

- `IOClass` — `"AppleHIDKeyboardEventDriverV2"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `["AppleHIDKeyboardEventDriverV2"]`

### Generic Touch - Apple USB

- `IOClass` — `"AppleMultitouchHIDService"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### Keyboard - USB/SPI

- `IOClass` — `"AppleHIDKeyboardEventDriverV2"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `["AppleHIDKeyboardEventDriverV2"]`

### Keyboard DM - BT - External

- `IOClass` — `"AppleDeviceManagementHIDEventService"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `["AppleDeviceManagementHIDEventService"]`

### Keyboard DM - USB - External

- `IOClass` — `"AppleDeviceManagementHIDEventService"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `["AppleDeviceManagementHIDEventService"]`

### Keyboard Gen 2 - BT - External

- `IOClass` — `"AppleHIDKeyboardEventDriverV2"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `["AppleHIDKeyboardEventDriverV2"]`

### Keyboard Gen 2 - USB - External

- `IOClass` — `"AppleHIDKeyboardEventDriverV2"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `["AppleHIDKeyboardEventDriverV2"]`

### Trackpad HID Bridge - MT

- `IOClass` — `"AppleMultitouchTrackpadHIDEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `["AppleMultitouchTrackpadHIDEventDriver"]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
