# AppleDPDisplay.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleDPDisplay.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleDPDisplay`.
- Version: `1`.
- Declared executable: `AppleDPDisplay`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.iokit.IOAVFamily`.
- Declared kernel dependency `com.apple.iokit.IODisplayPortFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### AppleAgileDPDisplay

- `IOClass` — `"AppleAgileDPDisplay"`
- `IOProviderClass` — `"IODPEmbeddedDevice"`
- `IONameMatch` — `"lcd,edp"`
- `observed_classes` — `[]`

### AppleAgileDPDisplaySACController

- `IOClass` — `"AppleAgileDPDisplaySACController"`
- `IOProviderClass` — `"IOService"`
- `IONameMatch` — `"lpdp-sac"`
- `observed_classes` — `[]`

### AppleDPDisplay

- `IOClass` — `"AppleDPDisplay"`
- `IOProviderClass` — `"IODPEmbeddedDevice"`
- `IONameMatch` — `"lcd,edp"`
- `observed_classes` — `[]`

### AppleDPDisplayBacklightController

- `IOClass` — `"AppleDPDisplayBacklightController"`
- `IOProviderClass` — `"IOService"`
- `IONameMatch` — `"lpdp-backlight"`
- `observed_classes` — `[]`

### AppleDPDisplayPowerController

- `IOClass` — `"AppleDPDisplayPowerController"`
- `IOProviderClass` — `"IODPController"`
- `observed_classes` — `[]`

### AppleParadeDP805

- `IOClass` — `"AppleParadeDP805"`
- `IOProviderClass` — `"IODPEmbeddedDevice"`
- `IONameMatch` — `"parade,DP805"`
- `observed_classes` — `[]`

### AppleParadeDP825

- `IOClass` — `"AppleParadeDP825"`
- `IOProviderClass` — `"IODPEmbeddedDevice"`
- `IONameMatch` — `"parade,DP825"`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
