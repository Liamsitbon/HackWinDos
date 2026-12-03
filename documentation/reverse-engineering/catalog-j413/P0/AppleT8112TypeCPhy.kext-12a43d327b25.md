# AppleT8112TypeCPhy.kext

Priority **P0** · Windows boot and platform contracts.

Family **platform**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleTypeCPhy.kext/Contents/PlugIns/AppleT8112TypeCPhy.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleT8112TypeCPhy`.
- Version: `1`.
- Declared executable: `AppleT8112TypeCPhy`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleT8103TypeCPhy`.
- Declared kernel dependency `com.apple.driver.AppleTypeCPhy`.
- Declared kernel dependency `com.apple.iokit.IOAccessoryManager`.
- Declared kernel dependency `com.apple.iokit.IOPortFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.

### AppleT8112TypeCPhy

- `IOClass` — `"AppleT8112TypeCPhy"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"atc-phy,t8112"`
- `observed_classes` — `["AppleT8112TypeCPhy"]`

## Windows boundary

Verify the J413 ADT, m1n1 handoff and Mu ACPI resources. Establish DMA, IRQ and power ownership at the platform layer.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
