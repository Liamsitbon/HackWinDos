# AppleAHCIPort.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleAHCIPort.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleAHCIPort`.
- Version: `392`.
- Declared executable: `AppleAHCIPort`.
- Loaded kernel ID: no.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.iokit.IOAHCIFamily`.
- Declared kernel dependency `com.apple.iokit.IOPCIFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.

### ASMedia1062

- `IOClass` — `"ASMediaAppleAHCI"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IOPCIClassMatch` — `"0x01018500&0xffffff00"`
- `observed_classes` — `[]`

### AppleSATAExpress

- `IOClass` — `"AppleSATAExpress"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IOPCIPrimaryMatch` — `"0xa801144d"`
- `observed_classes` — `[]`

### GenericAHCI

- `IOClass` — `"AppleAHCI"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IOPCIClassMatch` — `"0x01060100&0xffffff00"`
- `observed_classes` — `[]`

### ICH10AHCI

- `IOClass` — `"AppleAHCI"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IOPCIPrimaryMatch` — `"0x3a228086"`
- `observed_classes` — `[]`

### ICH6 ESB2 AHCI

- `IOClass` — `"AppleAHCI"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IOPCIPrimaryMatch` — `"0x26818086"`
- `observed_classes` — `[]`

### ICH7MAHCI

- `IOClass` — `"AppleAHCI"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IOPCIPrimaryMatch` — `"0x27c58086"`
- `observed_classes` — `[]`

### Intel10SeriesAHCI

- `IOClass` — `"AppleIntelPchSeriesAHCI"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IONameMatch` — `["pci8086,9d03", "pci8086,a102"]`
- `observed_classes` — `[]`

### Intel11SeriesAHCI

- `IOClass` — `"AppleIntelPchSeriesAHCI"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IONameMatch` — `["pci8086,a352"]`
- `observed_classes` — `[]`

### Intel12SeriesAHCI

- `IOClass` — `"AppleIntelPchSeriesAHCI"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IONameMatch` — `["pci8086,a182"]`
- `observed_classes` — `[]`

### Intel5SeriesAHCI

- `IOClass` — `"AppleIntelPchSeriesAHCI"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IONameMatch` — `["pci8086,3b29", "pci8086,3b22", "pci8086,3b2f"]`
- `observed_classes` — `[]`

### Intel6SeriesAHCI

- `IOClass` — `"AppleIntelPchSeriesAHCI"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IONameMatch` — `["pci8086,1c02", "pci8086,1c03"]`
- `observed_classes` — `[]`

### Intel7SeriesAHCI

- `IOClass` — `"AppleIntelPchSeriesAHCI"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IONameMatch` — `["pci8086,1e02", "pci8086,1e03"]`
- `observed_classes` — `[]`

### Intel8SeriesAHCI

- `IOClass` — `"AppleIntelPchSeriesAHCI"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IONameMatch` — `["pci8086,8c02", "pci8086,8c03", "pci8086,9c03"]`
- `observed_classes` — `[]`

### Intel9SeriesAHCI

- `IOClass` — `"AppleIntelPchSeriesAHCI"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IONameMatch` — `["pci8086,9c83", "pci8086,8c83"]`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
