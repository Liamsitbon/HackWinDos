# AppleMobileDispH14G-DCP.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleMobileDispH14G-DCP.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleMobileDispH14G-DCP`.
- Version: `140.0`.
- Declared executable: `AppleMobileDispH14G-DCP`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.AUC`.
- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.driver.AppleM2ScalerCSCDriver`.
- Declared kernel dependency `com.apple.driver.AppleSEPManager`.
- Declared kernel dependency `com.apple.driver.IOSlaveProcessor`.
- Declared kernel dependency `com.apple.driver.RTBuddy`.
- Declared kernel dependency `com.apple.iokit.IOAVFamily`.
- Declared kernel dependency `com.apple.iokit.IOMobileGraphicsFamily`.
- Declared kernel dependency `com.apple.iokit.IOMobileGraphicsFamily-DCP`.
- Declared kernel dependency `com.apple.iokit.IOSurface`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### AppleADBE0-8970X

- `IOClass` — `"AppleCLCD2"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["disp0,t8112", "dispext0,t8112"]`
- `observed_classes` — `["AppleCLCD2"]`

### AppleDCPLinkServiceSoC

- `IOClass` — `"AppleDCPLinkServiceSoC"`
- `IOProviderClass` — `"RTBuddyEndpointService"`
- `IONameMatch` — `["DCPEndpoint24", "DCPEXTEndpoint24"]`
- `observed_classes` — `["AppleDCPLinkServiceSoC"]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
