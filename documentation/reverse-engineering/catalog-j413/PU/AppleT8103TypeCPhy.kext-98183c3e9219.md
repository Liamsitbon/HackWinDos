# AppleT8103TypeCPhy.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleTypeCPhy.kext/Contents/PlugIns/AppleT8103TypeCPhy.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleT8103TypeCPhy`.
- Version: `1`.
- Declared executable: `AppleT8103TypeCPhy`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleTypeCPhy`.
- Declared kernel dependency `com.apple.iokit.IOAccessoryManager`.
- Declared kernel dependency `com.apple.iokit.IOPortFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.

### AppleT8103TypeCPhy

- `IOClass` — `"AppleT8103TypeCPhy"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"atc-phy,t8103"`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
