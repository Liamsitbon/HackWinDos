# DCPDPFamilyProxy.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/DCPDPFamilyProxy.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.DCPDPFamilyProxy`.
- Version: `1`.
- Declared executable: `DCPDPFamilyProxy`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleFirmwareKit`.
- Declared kernel dependency `com.apple.driver.DCPAVFamilyProxy`.
- Declared kernel dependency `com.apple.iokit.IOAVFamily`.
- Declared kernel dependency `com.apple.iokit.IODisplayPortFamily`.
- Declared kernel dependency `com.apple.kpi.iokit`.

### DCPDPControllerProxy

- `IOClass` — `"DCPDPControllerProxy"`
- `IOProviderClass` — `"AFKEndpointInterface"`
- `IOPropertyMatchKeys` — `["EPICName"]`
- `observed_classes` — `["DCPDPControllerProxy"]`

### DCPDPDeviceProxy

- `IOClass` — `"DCPDPDeviceProxy"`
- `IOProviderClass` — `"AFKEndpointInterface"`
- `IOPropertyMatchKeys` — `["EPICName"]`
- `observed_classes` — `["DCPDPDeviceProxy"]`

### DCPDPServiceProxy

- `IOClass` — `"DCPDPServiceProxy"`
- `IOProviderClass` — `"AFKEndpointInterface"`
- `IOPropertyMatchKeys` — `["EPICName"]`
- `observed_classes` — `["DCPDPServiceProxy"]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
