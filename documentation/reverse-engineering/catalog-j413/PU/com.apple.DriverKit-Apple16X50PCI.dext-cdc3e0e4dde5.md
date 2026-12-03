# com.apple.DriverKit-Apple16X50PCI.dext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/DriverExtensions/com.apple.DriverKit-Apple16X50PCI.dext`.
- Component kind: `dext`.
- Bundle identifier: `com.apple.DriverKit-Apple16X50PCI`.
- Version: `1`.
- Declared executable: `com.apple.DriverKit-Apple16X50PCI`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Info.plist`.

## Dependencies and matching

No kernel dependency listed in the collected metadata.

### DriverKit-Apple16X50PCI

- `IOClass` — `"IOUserService"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IOUserClass` — `"Apple16X50PCI"`
- `IOPCIClassMatch` — `"0x07000000&0xFFFF0000"`
- `observed_classes` — `["IOUserService"]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
