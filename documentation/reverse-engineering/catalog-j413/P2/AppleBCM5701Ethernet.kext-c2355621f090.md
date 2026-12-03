# AppleBCM5701Ethernet.kext

Priority **P2** · Filesystem access and daily-use hardware.

Family **network-radio**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/IONetworkingFamily.kext/Contents/PlugIns/AppleBCM5701Ethernet.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.iokit.AppleBCM5701Ethernet`.
- Version: `11.0.0`.
- Declared executable: `AppleBCM5701Ethernet`.
- Loaded kernel ID: no.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.mDNSOffloadUserClient`.
- Declared kernel dependency `com.apple.iokit.IONetworkingFamily`.
- Declared kernel dependency `com.apple.iokit.IOPCIFamily`.
- Declared kernel dependency `com.apple.iokit.IOTimeSyncFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.

### PCI Matching

- `IOClass` — `"BCM5701Enet"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IONameMatch` — `["pci14e4,1684", "pci14e4,16b0", "pci14e4,16b4", "pci14e4,1682", "pci14e4,1686"]`
- `observed_classes` — `[]`

### Placeholder

- `IOClass` — `"AppleBCM5701Placeholder"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"placeholder,bcm5701"`
- `observed_classes` — `[]`

## Windows boundary

Verify the attached device and firmware before choosing WiFiCx, NDIS/NetAdapterCx or Bluetooth HCI.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
