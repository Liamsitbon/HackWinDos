# AppleBCMWLANBusInterfacePCIeMac.kext

Priority **P4** · Apple runtime, app components and alternatives without J413 evidence.

Family **unqualified-variant**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleBCMWLANBusInterfacePCIeMac.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleBCMWLANBusInterfacePCIeMac`.
- Version: `1`.
- Declared executable: `AppleBCMWLANBusInterfacePCIeMac`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleBCMWLANCoreMac`.
- Declared kernel dependency `com.apple.driver.AppleOLYHALMac`.
- Declared kernel dependency `com.apple.driver.IOImageLoader`.
- Declared kernel dependency `com.apple.driver.corecapture`.
- Declared kernel dependency `com.apple.iokit.CoreAnalyticsFamily`.
- Declared kernel dependency `com.apple.iokit.IO80211Family`.
- Declared kernel dependency `com.apple.iokit.IONetworkingFamily`.
- Declared kernel dependency `com.apple.iokit.IOPCIFamily`.
- Declared kernel dependency `com.apple.iokit.IOSkywalkFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### 80211PCI

- `IOClass` — `"AppleBCMWLANBusInterfacePCIe"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IONameMatch` — `["pci14e4,4425"]`
- `observed_classes` — `[]`

### 80211PCI-AMFM

- `IOClass` — `"AppleBCMWLANBusInterfacePCIe"`
- `IOProviderClass` — `"IOACPIPlatformDevice"`
- `IONameMatch` — `"APP00DA"`
- `observed_classes` — `[]`

## Windows boundary

Confirm board, chip and provider before assigning this inactive variant to the J413 hardware path.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
