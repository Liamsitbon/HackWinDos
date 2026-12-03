# IODisplayPortFamily.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/IODisplayPortFamily.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.iokit.IODisplayPortFamily`.
- Version: `1.0.0`.
- Declared executable: `IODisplayPortFamily`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.iokit.IOAVFamily`.
- Declared kernel dependency `com.apple.iokit.IOAccessoryManager`.
- Declared kernel dependency `com.apple.iokit.IOCECFamily`.
- Declared kernel dependency `com.apple.iokit.IOHDCPFamily`.
- Declared kernel dependency `com.apple.iokit.IOPortFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### IODP13Service

- `IOClass` — `"IODP13Service"`
- `IOProviderClass` — `"IODPDevice"`
- `observed_classes` — `[]`

### IODPCECController

- `IOClass` — `"IODPCECController"`
- `IOProviderClass` — `"IODPController"`
- `observed_classes` — `[]`

### IODPLegacyDualDVIService

- `IOClass` — `"IODPLegacyDualDVIService"`
- `IOProviderClass` — `"IODPDevice"`
- `observed_classes` — `[]`

### IODPService

- `IOClass` — `"IODPService"`
- `IOProviderClass` — `"IODPDevice"`
- `observed_classes` — `[]`

### IODPServiceAUXOnly

- `IOClass` — `"IODPServiceAUXOnly"`
- `IOProviderClass` — `"IODPDevice"`
- `observed_classes` — `[]`

### IODPTXVirtualPort

- `IOClass` — `"IODPTXVirtualPort"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["AAPL,atc-dpphy", "AAPL,atc-dpin", "AAPL,dptx-phy"]`
- `IOPropertyMatchKeys` — `["VirtualMode"]`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
