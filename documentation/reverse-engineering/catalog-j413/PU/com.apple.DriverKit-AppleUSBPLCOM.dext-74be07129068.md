# com.apple.DriverKit-AppleUSBPLCOM.dext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/DriverExtensions/com.apple.DriverKit-AppleUSBPLCOM.dext`.
- Component kind: `dext`.
- Bundle identifier: `com.apple.DriverKit-AppleUSBPLCOM`.
- Version: `1`.
- Declared executable: `com.apple.DriverKit-AppleUSBPLCOM`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Info.plist`.

## Dependencies and matching

No kernel dependency listed in the collected metadata.

### DK-0557_2008

- `IOClass` — `"IOUserSerial"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `IOUserClass` — `"AppleUSBPLCOM"`
- `observed_classes` — `["IOUserSerial"]`

### DK-067B_2303

- `IOClass` — `"IOUserSerial"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `IOUserClass` — `"AppleUSBPLCOM"`
- `observed_classes` — `["IOUserSerial"]`

### DK-067B_2304

- `IOClass` — `"IOUserSerial"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `IOUserClass` — `"AppleUSBPLCOM"`
- `observed_classes` — `["IOUserSerial"]`

### DK-067B_A100

- `IOClass` — `"IOUserSerial"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `IOUserClass` — `"AppleUSBPLCOM"`
- `observed_classes` — `["IOUserSerial"]`

### DK-067B_E1F1

- `IOClass` — `"IOUserSerial"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `IOUserClass` — `"AppleUSBPLCOM"`
- `observed_classes` — `["IOUserSerial"]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
