# BCMWLANFirmware4378_Hashstore.kext

Priority **P2** · Filesystem access and daily-use hardware.

Family **network-radio**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/BCMWLANFirmware4378_Hashstore.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.BCMWLANFirmware4378.Hashstore`.
- Version: `1`.
- Declared executable: `BCMWLANFirmware4378_Hashstore`.
- Loaded kernel ID: no.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.IOImageLoader`.
- Declared kernel dependency `com.apple.driver.corecapture`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.

### BCMWLANFirmware 4378 Hashstore

- `IOClass` — `"BCMWLANFirmware4378_Hashstore"`
- `IOProviderClass` — `"IOImageLoader"`
- `IOPropertyMatchKeys` — `["consumer-id"]`
- `observed_classes` — `[]`

## Windows boundary

Verify the attached device and firmware before choosing WiFiCx, NDIS/NetAdapterCx or Bluetooth HCI.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
