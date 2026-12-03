# AppleThunderboltEDMSource.kext

Priority **P3** · Additional hardware to investigate.

Family **media-accessories**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleThunderboltEDMService.kext/Contents/PlugIns/AppleThunderboltEDMSource.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleThunderboltEDMSource`.
- Version: `5.0.3`.
- Declared executable: `AppleThunderboltEDMSource`.
- Loaded kernel ID: no.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleThunderboltDPAdapterFamily`.
- Declared kernel dependency `com.apple.driver.AppleThunderboltDPInAdapter`.
- Declared kernel dependency `com.apple.iokit.IOThunderboltFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.

### AppleThunderboltEDMSourceGFXPolicy1

- `IOClass` — `"AppleThunderboltEDMSourceGFXPolicy1"`
- `IOProviderClass` — `"IOThunderboltXDomainService"`
- `IOPropertyMatchKeys` — `["Protocol Revision", "Protocol Version", "Service Key"]`
- `observed_classes` — `[]`

### AppleThunderboltEDMSourceGFXPolicy2

- `IOClass` — `"AppleThunderboltEDMSourceGFXPolicy2"`
- `IOProviderClass` — `"IOThunderboltXDomainService"`
- `IOPropertyMatchKeys` — `["Protocol Revision", "Protocol Version", "Service Key"]`
- `observed_classes` — `[]`

## Windows boundary

Identify the service/provider and hardware transport before selecting an inbox driver or device-specific runtime model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
