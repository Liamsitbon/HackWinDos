# AppleS5L8960XUSB.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleS5L8960XUSB.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleS5L8960XUSB`.
- Version: `1`.
- Declared executable: `AppleS5L8960XUSB`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.driver.AppleEmbeddedUSB`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### AppleS5L8960XUSBArbitrator

- `IOClass` — `"AppleS5L8960XUSBArbitrator"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"usb-complex,s5l8960x"`
- `observed_classes` — `[]`

### AppleS5L8960XUSBPhy

- `IOClass` — `"AppleS5L8960XUSBPhy"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"otgphyctrl,s5l8960x"`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
