# AppleCentauriControl.dext

Priority **P2** · Filesystem access and daily-use hardware.

Family **network-radio**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/DriverExtensions/AppleCentauriControl.dext`.
- Component kind: `dext`.
- Bundle identifier: `com.apple.driver.AppleCentauriControl`.
- Version: `1`.
- Declared executable: `AppleCentauriControl`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Info.plist`.

## Dependencies and matching

No kernel dependency listed in the collected metadata.

### AirshipDriverControl

- `IOClass` — `"IOUserService"`
- `IOProviderClass` — `"IOUserService"`
- `IOUserClass` — `"AirshipDriverDK"`
- `IONameMatch` — `"CentauriControl"`
- `observed_classes` — `["IOUserService"]`

### CentauriControl

- `IOClass` — `"IOUserService"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IOUserClass` — `"CentauriControl"`
- `observed_classes` — `["IOUserService"]`

### CentauriControlCCPlugin

- `IOClass` — `"IOUserService"`
- `IOProviderClass` — `"IOUserService"`
- `IOUserClass` — `"CentauriDebugPluginCC"`
- `IONameMatch` — `"CCPluginNubControl"`
- `observed_classes` — `["IOUserService"]`

### CentauriControlPCI

- `IOClass` — `"IOUserService"`
- `IOProviderClass` — `"IOUserService"`
- `IOUserClass` — `"CentauriSubsystemPCI"`
- `IONameMatch` — `"CentauriControl"`
- `observed_classes` — `["IOUserService"]`

### CentauriControlSystemEvents

- `IOClass` — `"IOUserService"`
- `IOProviderClass` — `"IOUserService"`
- `IOUserClass` — `"CentauriControlSystemEvents"`
- `IONameMatch` — `"AirshipDriverDKControl"`
- `observed_classes` — `["IOUserService"]`

### CentauriDebugControl

- `IOClass` — `"IOUserService"`
- `IOProviderClass` — `"IOUserService"`
- `IOUserClass` — `"CentauriDebug"`
- `IONameMatch` — `"AirshipDriverDKControl"`
- `observed_classes` — `["IOUserService"]`

### CoProcBinaryLoggerControl

- `IOClass` — `"IOUserService"`
- `IOProviderClass` — `"IOUserService"`
- `IOUserClass` — `"CoProcBinaryLogger"`
- `IONameMatch` — `"AirshipDriverDKControl"`
- `observed_classes` — `["IOUserService"]`

## Windows boundary

Verify the attached device and firmware before choosing WiFiCx, NDIS/NetAdapterCx or Bluetooth HCI.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
