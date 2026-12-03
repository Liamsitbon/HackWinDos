# IOUSBDeviceFamily.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/IOUSBDeviceFamily.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.iokit.IOUSBDeviceFamily`.
- Version: `2.0.0`.
- Declared executable: `IOUSBDeviceFamily`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.usb.AppleUSBCommon`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.

### Configuration-iBridgeBringup

- `IOClass` — `"IOUSBDeviceConfigurator"`
- `IOProviderClass` — `"IOUSBDeviceController"`
- `IOPropertyMatchKeys` — `["ConfigurationType"]`
- `observed_classes` — `["IOUSBDeviceConfigurator"]`

### Configuration-ncmAuxBringup

- `IOClass` — `"IOUSBDeviceConfigurator"`
- `IOProviderClass` — `"IOUSBDeviceController"`
- `IOPropertyMatchKeys` — `["ConfigurationType"]`
- `observed_classes` — `["IOUSBDeviceConfigurator"]`

### Configuration-ncmAuxOnlyBringup

- `IOClass` — `"IOUSBDeviceConfigurator"`
- `IOProviderClass` — `"IOUSBDeviceController"`
- `IOPropertyMatchKeys` — `["ConfigurationType"]`
- `observed_classes` — `["IOUSBDeviceConfigurator"]`

### Configuration-ncmBringup

- `IOClass` — `"IOUSBDeviceConfigurator"`
- `IOProviderClass` — `"IOUSBDeviceController"`
- `IOPropertyMatchKeys` — `["ConfigurationType"]`
- `observed_classes` — `["IOUSBDeviceConfigurator"]`

### Configuration-standardBringup

- `IOClass` — `"IOUSBDeviceConfigurator"`
- `IOProviderClass` — `"IOUSBDeviceController"`
- `IOPropertyMatchKeys` — `["ConfigurationType"]`
- `observed_classes` — `["IOUSBDeviceConfigurator"]`

### ReservedInterface

- `IOClass` — `"IOUSBDeviceInterfaceReserved"`
- `IOProviderClass` — `"IOUSBDeviceInterface"`
- `IOPropertyMatchKeys` — `["USBDeviceFunction"]`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
