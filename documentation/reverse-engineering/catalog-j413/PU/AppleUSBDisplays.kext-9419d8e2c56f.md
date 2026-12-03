# AppleUSBDisplays.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleUSBDisplays.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleUSBDisplays`.
- Version: `380`.
- Declared executable: `AppleUSBDisplays`.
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

### 05AC-921B-0001

- `IOClass` — `"AppleUSBDisplays"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### 05AC-921C-0001

- `IOClass` — `"AppleUSBDisplays"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### 05AC-921D-0001

- `IOClass` — `"AppleUSBDisplays"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### 05AC-921E-0001

- `IOClass` — `"AppleUSBDisplays"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### 05AC-921F-0001

- `IOClass` — `"AppleUSBDisplays"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### 05AC-9220-0001

- `IOClass` — `"AppleUSBDisplays"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### 05AC-9221-0001

- `IOClass` — `"AppleUSBDisplays"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### 05AC-9222-0001

- `IOClass` — `"AppleUSBDisplays"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### 05AC-9223-0001

- `IOClass` — `"AppleUSBDisplays"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### 05AC-9227-0002

- `IOClass` — `"AppleUSBDisplays"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### 05AC-9227-composite

- `IOClass` — `"AppleUSBHostCompositeDevice"`
- `IOProviderClass` — `"IOUSBHostDevice"`
- `observed_classes` — `[]`

### 05AC-9230-0001

- `IOClass` — `"AppleUSBDisplays"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### 05AC-9231-0001

- `IOClass` — `"AppleUSBDisplays"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### 05AC-9232-0001

- `IOClass` — `"AppleUSBDisplays"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### 05AC-9233-0001

- `IOClass` — `"AppleUSBDisplays"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### 05AC-9234-0001

- `IOClass` — `"AppleUSBDisplays"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### 05AC-9235-0001

- `IOClass` — `"AppleUSBDisplays"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### 05AC-9236-0002

- `IOClass` — `"AppleUSBDisplays"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### 05AC-9237-0001

- `IOClass` — `"AppleUSBDisplays"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### 05AC-92xx

- `IOClass` — `"AppleUSBDisplays"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
