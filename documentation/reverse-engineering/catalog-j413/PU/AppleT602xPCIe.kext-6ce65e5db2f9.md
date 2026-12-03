# AppleT602xPCIe.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleT602xPCIe.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleT602xPCIe`.
- Version: `1`.
- Declared executable: `AppleT602xPCIe`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.driver.AppleEmbeddedPCIE`.
- Declared kernel dependency `com.apple.driver.AppleT6020PCIePIODMA`.
- Declared kernel dependency `com.apple.iokit.IOPCIFamily`.
- Declared kernel dependency `com.apple.iokit.IOReportFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### AppleT6020PCIe

- `IOClass` — `"AppleT6020PCIe"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"apcie,t6020"`
- `observed_classes` — `[]`

### AppleT6020PCIeGE

- `IOClass` — `"AppleT6020PCIeGE"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"apcie-ge,t6020"`
- `observed_classes` — `[]`

### AppleT6020PCIeGEHostBridge

- `IOClass` — `"AppleT6020PCIeGEHostBridge"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IONameMatch` — `"apcie-bridge"`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
