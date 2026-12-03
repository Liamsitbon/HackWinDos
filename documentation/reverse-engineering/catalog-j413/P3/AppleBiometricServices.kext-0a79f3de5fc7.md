# AppleBiometricServices.kext

Priority **P3** · Additional hardware to investigate.

Family **security-hardware**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleBiometricServices.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleBiometricServices`.
- Version: `1`.
- Declared executable: `AppleBiometricServices`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.driver.AppleMesaSEPDriver`.
- Declared kernel dependency `com.apple.iokit.IOBiometricFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### AppleBiometricServices

- `IOClass` — `"AppleBiometricServices"`
- `IOProviderClass` — `"AppleMesaSEPDriver"`
- `observed_classes` — `["AppleBiometricServices"]`

## Windows boundary

Document public interfaces and device roles. Preserve SEP authentication and key-management boundaries.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
