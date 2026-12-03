# AppleCentauriBeta.dext

Priority **P2** · Filesystem access and daily-use hardware.

Family **network-radio**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/DriverExtensions/AppleCentauriBeta.dext`.
- Component kind: `dext`.
- Bundle identifier: `com.apple.driver.AppleCentauriBeta`.
- Version: `1`.
- Declared executable: `AppleCentauriBeta`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Info.plist`.

## Dependencies and matching

No kernel dependency listed in the collected metadata.

### AirshipDriverBeta

- `IOClass` — `"IOUserService"`
- `IOProviderClass` — `"IOUserService"`
- `IOUserClass` — `"AirshipDriverDK"`
- `IONameMatch` — `"CentauriBeta"`
- `observed_classes` — `["IOUserService"]`

### CentauriBeta

- `IOClass` — `"IOUserService"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IOUserClass` — `"CentauriBeta"`
- `observed_classes` — `["IOUserService"]`

### CentauriBetaCCPlugin

- `IOClass` — `"IOUserService"`
- `IOProviderClass` — `"IOUserService"`
- `IOUserClass` — `"CentauriDebugPluginCC"`
- `IONameMatch` — `"CCPluginNubBeta"`
- `observed_classes` — `["IOUserService"]`

### CentauriBetaPCI

- `IOClass` — `"IOUserService"`
- `IOProviderClass` — `"IOUserService"`
- `IOUserClass` — `"CentauriSubsystemPCI"`
- `IONameMatch` — `"CentauriBeta"`
- `observed_classes` — `["IOUserService"]`

### CentauriDebugBeta

- `IOClass` — `"IOUserService"`
- `IOProviderClass` — `"IOUserService"`
- `IOUserClass` — `"CentauriDebug"`
- `IONameMatch` — `"AirshipDriverDKBeta"`
- `observed_classes` — `["IOUserService"]`

## Windows boundary

Verify the attached device and firmware before choosing WiFiCx, NDIS/NetAdapterCx or Bluetooth HCI.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
