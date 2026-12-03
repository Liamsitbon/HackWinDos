# com.apple.DriverKit-AppleEthernetE1000.dext

Priority **P2** · Filesystem access and daily-use hardware.

Family **network-radio**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/DriverExtensions/com.apple.DriverKit-AppleEthernetE1000.dext`.
- Component kind: `dext`.
- Bundle identifier: `com.apple.DriverKit-AppleEthernetE1000`.
- Version: `1`.
- Declared executable: `com.apple.DriverKit-AppleEthernetE1000`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.iokit.IOSkywalkFamily`.

### DriverKit_AppleEthernetE1000

- `IOClass` — `"IOUserNetworkEthernet"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IOUserClass` — `"DriverKit_AppleEthernetE1000"`
- `IOPCIClassMatch` — `"0x02000000&0xffffff00"`
- `observed_classes` — `[]`

## Windows boundary

Verify the attached device and firmware before choosing WiFiCx, NDIS/NetAdapterCx or Bluetooth HCI.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
