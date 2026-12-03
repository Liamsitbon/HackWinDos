# AppleBluetoothHIDKeyboard.kext

Priority **P1** · Built-in input, graphics and coprocessor transport.

Family **input**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleHIDKeyboard.kext/Contents/PlugIns/AppleBluetoothHIDKeyboard.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleBluetoothHIDKeyboard`.
- Version: `9070.3.1`.
- Declared executable: `AppleBluetoothHIDKeyboard`.
- Loaded kernel ID: no.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleHIDKeyboard`.
- Declared kernel dependency `com.apple.driver.IOBluetoothHIDDriver`.
- Declared kernel dependency `com.apple.iokit.IOHIDFamily`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.

### Wireless Keyboard 2004 ANSI

- `IOClass` — `"IOAppleBluetoothHIDDriver"`
- `IOProviderClass` — `"IOBluetoothL2CAPChannel"`
- `observed_classes` — `[]`

### Wireless Keyboard 2004 ISO

- `IOClass` — `"IOAppleBluetoothHIDDriver"`
- `IOProviderClass` — `"IOBluetoothL2CAPChannel"`
- `observed_classes` — `[]`

### Wireless Keyboard 2004 JIS

- `IOClass` — `"IOAppleBluetoothHIDDriver"`
- `IOProviderClass` — `"IOBluetoothL2CAPChannel"`
- `observed_classes` — `[]`

### Wireless Keyboard 2007 ANSI

- `IOClass` — `"IOAppleBluetoothHIDDriver"`
- `IOProviderClass` — `"IOBluetoothL2CAPChannel"`
- `observed_classes` — `[]`

### Wireless Keyboard 2007 ISO

- `IOClass` — `"IOAppleBluetoothHIDDriver"`
- `IOProviderClass` — `"IOBluetoothL2CAPChannel"`
- `observed_classes` — `[]`

### Wireless Keyboard 2007 JIS

- `IOClass` — `"IOAppleBluetoothHIDDriver"`
- `IOProviderClass` — `"IOBluetoothL2CAPChannel"`
- `observed_classes` — `[]`

### Wireless Keyboard 2009 ANSI

- `IOClass` — `"AppleBluetoothHIDKeyboard"`
- `IOProviderClass` — `"IOBluetoothL2CAPChannel"`
- `observed_classes` — `[]`

### Wireless Keyboard 2009 B ANSI

- `IOClass` — `"AppleBluetoothHIDKeyboard"`
- `IOProviderClass` — `"IOBluetoothL2CAPChannel"`
- `observed_classes` — `[]`

### Wireless Keyboard 2009 B ISO

- `IOClass` — `"AppleBluetoothHIDKeyboard"`
- `IOProviderClass` — `"IOBluetoothL2CAPChannel"`
- `observed_classes` — `[]`

### Wireless Keyboard 2009 B JIS

- `IOClass` — `"AppleBluetoothHIDKeyboard"`
- `IOProviderClass` — `"IOBluetoothL2CAPChannel"`
- `observed_classes` — `[]`

### Wireless Keyboard 2009 ISO

- `IOClass` — `"AppleBluetoothHIDKeyboard"`
- `IOProviderClass` — `"IOBluetoothL2CAPChannel"`
- `observed_classes` — `[]`

### Wireless Keyboard 2009 JIS

- `IOClass` — `"AppleBluetoothHIDKeyboard"`
- `IOProviderClass` — `"IOBluetoothL2CAPChannel"`
- `observed_classes` — `[]`

## Windows boundary

Confirm the DockChannel/MTP resources and startup sequence, parse real HID descriptors, then publish verified keyboard and touchpad reports through VHF.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
