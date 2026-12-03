# AppleIRController.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleIRController.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleIRController`.
- Version: `364`.
- Declared executable: `AppleIRController`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.usb.AppleUSBHostCompositeDevice`.
- Declared kernel dependency `com.apple.driver.usb.IOUSBHostHIDDevice`.
- Declared kernel dependency `com.apple.iokit.IOHIDFamily`.
- Declared kernel dependency `com.apple.iokit.IOUSBHostFamily`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.

### AppleIRController

- `IOClass` — `"AppleIRController"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### AppleIRController-composite

- `IOClass` — `"AppleIRController"`
- `IOProviderClass` — `"AppleUSBHostCompositeDevice"`
- `observed_classes` — `[]`

### AppleIRController2

- `IOClass` — `"AppleIRController"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### AppleIRController2-composite

- `IOClass` — `"AppleIRController"`
- `IOProviderClass` — `"AppleUSBHostCompositeDevice"`
- `observed_classes` — `[]`

### AppleIRController3

- `IOClass` — `"AppleIRController"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### AppleIRController4

- `IOClass` — `"AppleIRController"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### AppleIRController4-composite

- `IOClass` — `"AppleIRController"`
- `IOProviderClass` — `"AppleUSBHostCompositeDevice"`
- `observed_classes` — `[]`

### AppleIRController5

- `IOClass` — `"AppleIRController"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### AppleIRController6

- `IOClass` — `"AppleIRController"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### AppleIRHIDEventDriver

- `IOClass` — `"AppleIRHIDEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `IOPropertyMatchKeys` — `["Product"]`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
