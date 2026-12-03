# AppleUSBDeviceNCM.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleUSBDeviceNCM.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleUSBDeviceNCM`.
- Version: `5.0.0`.
- Declared executable: `AppleUSBDeviceNCM`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.driver.usb.networking`.
- Declared kernel dependency `com.apple.iokit.IONetworkingFamily`.
- Declared kernel dependency `com.apple.iokit.IOUSBDeviceFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.

### USB Device NCM Control

- `IOClass` — `"AppleUSBDeviceNCM11Control"`
- `IOProviderClass` — `"IOUSBDeviceInterface"`
- `IOPropertyMatchKeys` — `["USBDeviceFunction"]`
- `observed_classes` — `["AppleUSBDeviceNCM11Control"]`

### USB Device NCM Control Aux

- `IOClass` — `"AppleUSBDeviceNCM11Control"`
- `IOProviderClass` — `"IOUSBDeviceInterface"`
- `IOPropertyMatchKeys` — `["USBDeviceFunction"]`
- `observed_classes` — `["AppleUSBDeviceNCM11Control"]`

### USB Device NCM Control Direct

- `IOClass` — `"AppleUSBDeviceNCM11Control"`
- `IOProviderClass` — `"IOUSBDeviceInterface"`
- `IOPropertyMatchKeys` — `["USBDeviceFunction"]`
- `observed_classes` — `["AppleUSBDeviceNCM11Control"]`

### USB Device NCM Data

- `IOClass` — `"AppleUSBDeviceNCM11Data"`
- `IOProviderClass` — `"IOUSBDeviceInterface"`
- `IOPropertyMatchKeys` — `["USBDeviceFunction"]`
- `observed_classes` — `["AppleUSBDeviceNCM11Data"]`

### USB Device NCM Data Aux

- `IOClass` — `"AppleUSBDeviceNCM11Data"`
- `IOProviderClass` — `"IOUSBDeviceInterface"`
- `IOPropertyMatchKeys` — `["USBDeviceFunction"]`
- `observed_classes` — `["AppleUSBDeviceNCM11Data"]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
