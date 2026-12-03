# VTLUSB3Transport.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/VTLUSB3Transport.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.VTLUSB3Transport`.
- Version: `1`.
- Declared executable: `VTLUSB3Transport`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.VTLAdapter`.
- Declared kernel dependency `com.apple.iokit.IOUSBDeviceFamily`.
- Declared kernel dependency `com.apple.iokit.IOUSBHostFamily`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### EmptyVTLInterface

- `IOClass` — `"EmptyVTLInterface"`
- `IOProviderClass` — `"IOUSBDeviceInterface"`
- `IOPropertyMatchKeys` — `["USBDeviceFunction"]`
- `observed_classes` — `[]`

### USB3DeviceTransport

- `IOClass` — `"USB3DeviceTransportInterface"`
- `IOProviderClass` — `"VTLUSB3TransportNub"`
- `IOPropertyMatchKeys` — `["VTLTransportNub"]`
- `observed_classes` — `[]`

### USB3HostTransport

- `IOClass` — `"USB3HostTransportInterface"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### VTLUSB3DeviceConfigurator

- `IOClass` — `"VTLUSB3DeviceConfigurator"`
- `IOProviderClass` — `"IOUSBDeviceInterface"`
- `IOPropertyMatchKeys` — `["USBDeviceFunction"]`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
