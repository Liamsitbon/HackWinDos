# AppleLSIFusionMPT.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleLSIFusionMPT.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleLSIFusionMPT`.
- Version: `3.8.0`.
- Declared executable: `AppleLSIFusionMPT`.
- Loaded kernel ID: no.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.iokit.IOPCIFamily`.
- Declared kernel dependency `com.apple.iokit.IOSCSIParallelFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.

### AppleLSIFusionFC

- `IOClass` — `"AppleLSIFusionFC"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IONameMatch` — `["IntraServer,fc", "pci1000,626", "pci1000,622", "pci1000,646"]`
- `observed_classes` — `[]`

### AppleLSIFusionSAS

- `IOClass` — `"AppleLSIFusionSAS"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IONameMatch` — `["LSILogic,sas", "pci1000,50", "pci1000,56", "pci1000,58"]`
- `observed_classes` — `[]`

### AppleLSIFusionSCSI

- `IOClass` — `"AppleLSIFusionSCSI"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IONameMatch` — `["LSILogic,scsi", "pci1000,30"]`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
