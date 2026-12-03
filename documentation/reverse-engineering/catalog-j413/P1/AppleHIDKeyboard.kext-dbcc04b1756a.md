# AppleHIDKeyboard.kext

Priority **P1** · Built-in input, graphics and coprocessor transport.

Family **input**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleHIDKeyboard.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleHIDKeyboard`.
- Version: `9070.3.1`.
- Declared executable: `AppleHIDKeyboard`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.iokit.IOHIDFamily`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.

### Wired Keyboard 2007 ANSI Map

- `IOClass` — `"AppleHIDKeyboardEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### Wired Keyboard 2007 B ANSI Map

- `IOClass` — `"AppleHIDKeyboardEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### Wired Keyboard 2007 B FW UPDATE Map

- `IOClass` — `"AppleHIDKeyboardEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### Wired Keyboard 2007 B ISO Map

- `IOClass` — `"AppleHIDKeyboardEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### Wired Keyboard 2007 B JIS Map

- `IOClass` — `"AppleHIDKeyboardEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### Wired Keyboard 2007 ISO Map

- `IOClass` — `"AppleHIDKeyboardEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### Wired Keyboard 2007 JIS Map

- `IOClass` — `"AppleHIDKeyboardEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### Wired Keyboard 2008 ANSI Map

- `IOClass` — `"AppleHIDKeyboardEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### Wired Keyboard 2008 ISO Map

- `IOClass` — `"AppleHIDKeyboardEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### Wired Keyboard 2008 JIS Map

- `IOClass` — `"AppleHIDKeyboardEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### Wireless Keyboard 2007 ANSI Map

- `IOClass` — `"AppleHIDKeyboardEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### Wireless Keyboard 2007 ISO Map

- `IOClass` — `"AppleHIDKeyboardEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### Wireless Keyboard 2007 JIS Map

- `IOClass` — `"AppleHIDKeyboardEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### Wireless Keyboard 2009 ANSI Map

- `IOClass` — `"AppleEmbeddedKeyboard"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### Wireless Keyboard 2009 B ANSI Map

- `IOClass` — `"AppleEmbeddedKeyboard"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### Wireless Keyboard 2009 B ISO Map

- `IOClass` — `"AppleEmbeddedKeyboard"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### Wireless Keyboard 2009 B JIS Map

- `IOClass` — `"AppleEmbeddedKeyboard"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### Wireless Keyboard 2009 ISO Map

- `IOClass` — `"AppleEmbeddedKeyboard"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### Wireless Keyboard 2009 JIS Map

- `IOClass` — `"AppleEmbeddedKeyboard"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

## Windows boundary

Confirm the DockChannel/MTP resources and startup sequence, parse real HID descriptors, then publish verified keyboard and touchpad reports through VHF.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
