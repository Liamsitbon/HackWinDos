# AppleT8027USB.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleT8027USB.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleT8027USB`.
- Version: `1`.
- Declared executable: `AppleT8027USB`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.driver.AppleEmbeddedUSB`.
- Declared kernel dependency `com.apple.driver.AppleS5L8960XUSB`.
- Declared kernel dependency `com.apple.driver.AppleT8011USB`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### AppleT8027USBArbitrator

- `IOClass` — `"AppleT8027USBArbitrator"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"usb-complex,t8027"`
- `observed_classes` — `[]`

### AppleT8027USBPhy

- `IOClass` — `"AppleT8027USBPhy"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"otgphyctrl,t8027"`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
