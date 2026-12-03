# IOSkywalkFamily.kext

Priority **P2** · Filesystem access and daily-use hardware.

Family **network-radio**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/IOSkywalkFamily.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.iokit.IOSkywalkFamily`.
- Version: `1.0`.
- Declared executable: `IOSkywalkFamily`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.mDNSOffloadUserClient`.
- Declared kernel dependency `com.apple.iokit.IONetworkingFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### IOSkywalkKernelPipeBSDClient

- `IOClass` — `"IOSkywalkKernelPipeBSDClient"`
- `IOProviderClass` — `"IOSkywalkInterface"`
- `observed_classes` — `["IOSkywalkKernelPipeBSDClient"]`

### IOSkywalkLegacyEthernet

- `IOClass` — `"IOSkywalkLegacyEthernet"`
- `IOProviderClass` — `"IOSkywalkEthernetInterface"`
- `observed_classes` — `["IOSkywalkLegacyEthernet"]`

### IOSkywalkNetworkBSDClient

- `IOClass` — `"IOSkywalkNetworkBSDClient"`
- `IOProviderClass` — `"IOSkywalkNetworkInterface"`
- `observed_classes` — `["IOSkywalkNetworkBSDClient"]`

## Windows boundary

Verify the attached device and firmware before choosing WiFiCx, NDIS/NetAdapterCx or Bluetooth HCI.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
