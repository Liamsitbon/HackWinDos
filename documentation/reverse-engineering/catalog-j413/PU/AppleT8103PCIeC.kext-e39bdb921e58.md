# AppleT8103PCIeC.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleT8103PCIeC.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleT8103PCIeC`.
- Version: `1`.
- Declared executable: `AppleT8103PCIeC`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.driver.AppleEmbeddedPCIE`.
- Declared kernel dependency `com.apple.driver.ApplePIODMA`.
- Declared kernel dependency `com.apple.driver.IODARTFamily`.
- Declared kernel dependency `com.apple.iokit.IOPCIFamily`.
- Declared kernel dependency `com.apple.iokit.IOReportFamily`.
- Declared kernel dependency `com.apple.iokit.IOThunderboltFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### ApplePCIECHostBridge

- `IOClass` — `"ApplePCIECHostBridge"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IONameMatch` — `"pciec-bridge"`
- `observed_classes` — `["ApplePCIECHostBridge"]`

### AppleT8103PCIeC

- `IOClass` — `"AppleT8103PCIeC"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"apciec,t8103"`
- `observed_classes` — `["AppleT8103PCIeC"]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
