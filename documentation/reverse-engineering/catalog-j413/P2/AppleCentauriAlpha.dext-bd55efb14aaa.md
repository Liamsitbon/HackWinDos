# AppleCentauriAlpha.dext

Priority **P2** · Filesystem access and daily-use hardware.

Family **network-radio**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/DriverExtensions/AppleCentauriAlpha.dext`.
- Component kind: `dext`.
- Bundle identifier: `com.apple.driver.AppleCentauriAlpha`.
- Version: `1`.
- Declared executable: `AppleCentauriAlpha`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.iokit.IOSkywalkFamily`.

### AirshipDriverAlpha

- `IOClass` — `"IOUserService"`
- `IOProviderClass` — `"IOUserService"`
- `IOUserClass` — `"AirshipDriverDK"`
- `IONameMatch` — `"CentauriAlpha"`
- `observed_classes` — `["IOUserService"]`

### AppleWLANDriver

- `IOClass` — `"IOUserService"`
- `IOProviderClass` — `"IOUserService"`
- `IOUserClass` — `"AppleWLANDriver"`
- `IONameMatch` — `"AirshipDriverDKAlpha"`
- `observed_classes` — `["IOUserService"]`

### CentauriAlpha

- `IOClass` — `"IOUserService"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IOUserClass` — `"CentauriAlpha"`
- `observed_classes` — `["IOUserService"]`

### CentauriAlphaCCPlugin

- `IOClass` — `"IOUserService"`
- `IOProviderClass` — `"IOUserService"`
- `IOUserClass` — `"CentauriDebugPluginCC"`
- `IONameMatch` — `"CCPluginNubAlpha"`
- `observed_classes` — `["IOUserService"]`

### CentauriAlphaPCI

- `IOClass` — `"IOUserService"`
- `IOProviderClass` — `"IOUserService"`
- `IOUserClass` — `"CentauriSubsystemPCI"`
- `IONameMatch` — `"CentauriAlpha"`
- `observed_classes` — `["IOUserService"]`

### CentauriDebugAlpha

- `IOClass` — `"IOUserService"`
- `IOProviderClass` — `"IOUserService"`
- `IOUserClass` — `"CentauriDebug"`
- `IONameMatch` — `"AirshipDriverDKAlpha"`
- `observed_classes` — `["IOUserService"]`

## Windows boundary

Verify the attached device and firmware before choosing WiFiCx, NDIS/NetAdapterCx or Bluetooth HCI.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
