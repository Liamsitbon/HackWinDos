# AppleThunderboltIP.kext

Priority **P3** · Additional hardware to investigate.

Family **media-accessories**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleThunderboltIP.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleThunderboltIP`.
- Version: `4.0.3`.
- Declared executable: `AppleThunderboltIP`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.iokit.IONetworkingFamily`.
- Declared kernel dependency `com.apple.iokit.IOPCIFamily`.
- Declared kernel dependency `com.apple.iokit.IOThunderboltFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.

### XDomainServiceConsumer

- `IOClass` — `"AppleThunderboltIPTransmitter"`
- `IOProviderClass` — `"IOThunderboltXDomainService"`
- `IOPropertyMatchKeys` — `["Protocol Version", "Service Key"]`
- `observed_classes` — `[]`

### XDomainServiceDriver

- `IOClass` — `"AppleThunderboltIPService"`
- `IOProviderClass` — `"IOThunderboltLocalNode"`
- `observed_classes` — `["AppleThunderboltIPService"]`

## Windows boundary

Identify the service/provider and hardware transport before selecting an inbox driver or device-specific runtime model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
