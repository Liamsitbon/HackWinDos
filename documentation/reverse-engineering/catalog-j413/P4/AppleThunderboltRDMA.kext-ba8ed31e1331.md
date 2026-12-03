# AppleThunderboltRDMA.kext

Priority **P4** · Apple runtime, app components and alternatives without J413 evidence.

Family **unqualified-variant**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleThunderboltRDMA.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleThunderboltRDMA`.
- Version: `0.0.1`.
- Declared executable: `AppleThunderboltRDMA`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.iokit.IONetworkingFamily`.
- Declared kernel dependency `com.apple.iokit.IOPCIFamily`.
- Declared kernel dependency `com.apple.iokit.IORDMAFamily`.
- Declared kernel dependency `com.apple.iokit.IOThunderboltFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.

### AppleThunderboltRDMAInterface

- `IOClass` — `"AppleThunderboltRDMAInterface"`
- `IOProviderClass` — `"AppleThunderboltRDMAPort"`
- `observed_classes` — `[]`

### AppleThunderboltRDMAPeerInterface

- `IOClass` — `"AppleThunderboltRDMAPeerInterface"`
- `IOProviderClass` — `"IOThunderboltXDomainService"`
- `IOPropertyMatchKeys` — `["Protocol ID", "Protocol Version"]`
- `observed_classes` — `[]`

### AppleThunderboltRDMAPort

- `IOClass` — `"AppleThunderboltRDMAPort"`
- `IOProviderClass` — `"IOThunderboltLocalNode"`
- `observed_classes` — `[]`

## Windows boundary

Confirm board, chip and provider before assigning this inactive variant to the J413 hardware path.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
