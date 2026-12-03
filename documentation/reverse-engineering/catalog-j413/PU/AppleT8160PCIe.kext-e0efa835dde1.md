# AppleT8160PCIe.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleT8160PCIe.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleT8160PCIe`.
- Version: `1`.
- Declared executable: `AppleT8160PCIe`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.driver.AppleEmbeddedPCIE`.
- Declared kernel dependency `com.apple.driver.AppleFirmwareKit`.
- Declared kernel dependency `com.apple.iokit.IOPCIFamily`.
- Declared kernel dependency `com.apple.iokit.IOReportFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### APCIECoreRCGen5PLCE

- `IOClass` — `"APCIECoreRCGen5PLCE"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"plce,t8160"`
- `observed_classes` — `[]`

### APCIECoreRCGen5p1HostBridge

- `IOClass` — `"APCIECoreRCGen5p1HostBridge"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IONameMatch` — `"apcie-bridge"`
- `observed_classes` — `[]`

### AppleT8160PCIe

- `IOClass` — `"AppleT8160PCIe"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"apcie,t8160"`
- `observed_classes` — `[]`

### RTKitPCIeTBClient0

- `IOClass` — `"AFKTightbeamEndpoint"`
- `IOProviderClass` — `"AFKEndpointInterface"`
- `IONameMatch` — `"com.apple.aop2.afksmplkext-0-com.apple.aop2.afksmplkext-0.ap.client-fwd"`
- `observed_classes` — `[]`

### RTKitPCIeTBClient1

- `IOClass` — `"AFKTightbeamEndpoint"`
- `IOProviderClass` — `"AFKEndpointInterface"`
- `IONameMatch` — `"com.apple.aop2.afksmplkext-1-com.apple.aop2.afksmplkext-1.ap.client-fwd"`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
