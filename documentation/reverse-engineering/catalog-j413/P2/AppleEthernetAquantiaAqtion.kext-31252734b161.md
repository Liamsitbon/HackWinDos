# AppleEthernetAquantiaAqtion.kext

Priority **P2** · Filesystem access and daily-use hardware.

Family **network-radio**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/IONetworkingFamily.kext/Contents/PlugIns/AppleEthernetAquantiaAqtion.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleEthernetAquantiaAqtion`.
- Version: `1.0.64`.
- Declared executable: `AppleEthernetAquantiaAqtion`.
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

### PCI AQC107 Matching

- `IOClass` — `"AppleEthernetAquantiaAqtion107"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IONameMatch` — `["pci1d6a,1", "pci1d6a,d107", "pci1d6a,7b1", "pci1d6a,80b1", "pci1d6a,87b1", "pci1d6a,88b1", "pci1d6a,89b1", "pci1d6a,91b1", "pci1d6a,92b1"]`
- `observed_classes` — `[]`

### PCI AQC113 Matching

- `IOClass` — `"AppleEthernetAquantiaAqtion113"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IONameMatch` — `["pci1d6a,c0", "pci1d6a,4c0", "pci1d6a,94c0", "pci1d6a,93c0", "pci1d6a,34c0"]`
- `observed_classes` — `[]`

## Windows boundary

Verify the attached device and firmware before choosing WiFiCx, NDIS/NetAdapterCx or Bluetooth HCI.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
