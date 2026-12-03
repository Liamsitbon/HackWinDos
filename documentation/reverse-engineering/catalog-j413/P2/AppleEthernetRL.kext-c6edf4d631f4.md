# AppleEthernetRL.kext

Priority **P2** · Filesystem access and daily-use hardware.

Family **network-radio**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/IONetworkingFamily.kext/Contents/PlugIns/AppleEthernetRL.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleEthernetRL`.
- Version: `1.0.0d1`.
- Declared executable: `AppleEthernetRL`.
- Loaded kernel ID: no.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleSkywalkAVB`.
- Declared kernel dependency `com.apple.iokit.IONetworkingFamily`.
- Declared kernel dependency `com.apple.iokit.IOPCIFamily`.
- Declared kernel dependency `com.apple.iokit.IOSkywalkFamily`.
- Declared kernel dependency `com.apple.iokit.IOTimeSyncFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### RTL8125

- `IOClass` — `"AppleEthernetRL"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IOPCIClassMatch` — `"0x02000000&0xffffff00"`
- `observed_classes` — `[]`

## Windows boundary

Verify the attached device and firmware before choosing WiFiCx, NDIS/NetAdapterCx or Bluetooth HCI.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
