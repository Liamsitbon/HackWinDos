# AppleBiometricSensor.kext

Priority **P3** · Additional hardware to investigate.

Family **security-hardware**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleBiometricSensor.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleBiometricSensor`.
- Version: `2`.
- Declared executable: `AppleBiometricSensor`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.iokit.CoreAnalyticsFamily`.
- Declared kernel dependency `com.apple.iokit.IOBiometricFamily`.
- Declared kernel dependency `com.apple.iokit.IOHIDFamily`.
- Declared kernel dependency `com.apple.iokit.IOReportFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### AppleMesa

- `IOClass` — `"AppleMesa"`
- `IOProviderClass` — `"AppleARMSPIDevice"`
- `IONameMatch` — `["biosensor,mesa"]`
- `observed_classes` — `[]`

### AppleMesaResources

- `IOClass` — `"AppleMesaResources"`
- `IOProviderClass` — `"IOResources"`
- `observed_classes` — `["AppleMesaResources"]`

### AppleMesaShim

- `IOClass` — `"AppleMesaShim"`
- `IOProviderClass` — `"AppleMesa"`
- `observed_classes` — `["AppleMesaShim"]`

### AppleSandDollar

- `IOClass` — `"AppleSandDollar"`
- `IOProviderClass` — `"AppleARMSPIDevice"`
- `IONameMatch` — `["biosensor,mesa"]`
- `observed_classes` — `["AppleSandDollar"]`

## Windows boundary

Document public interfaces and device roles. Preserve SEP authentication and key-management boundaries.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
