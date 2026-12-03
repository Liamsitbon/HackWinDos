# AppleI2CEthernetAquantia.kext

Priority **P2** · Filesystem access and daily-use hardware.

Family **network-radio**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/IONetworkingFamily.kext/Contents/PlugIns/AppleI2CEthernetAquantia.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleI2CEthernetAquantia`.
- Version: `1.0.0`.
- Declared executable: `AppleI2CEthernetAquantia`.
- Loaded kernel ID: no.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.iokit.IONetworkingFamily`.
- Declared kernel dependency `com.apple.iokit.IOSkywalkFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.

### AppleI2CEthernetAquantiaController

- `IOClass` — `"AppleI2CEthernetAquantiaControllerBSD"`
- `IOProviderClass` — `"AppleARMIICDevice"`
- `IONameMatch` — `"aqc-i2c,aqc107"`
- `observed_classes` — `[]`

## Windows boundary

Verify the attached device and firmware before choosing WiFiCx, NDIS/NetAdapterCx or Bluetooth HCI.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
