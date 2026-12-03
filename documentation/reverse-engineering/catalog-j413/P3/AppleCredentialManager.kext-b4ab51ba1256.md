# AppleCredentialManager.kext

Priority **P3** · Additional hardware to investigate.

Family **security-hardware**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleCredentialManager.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleCredentialManager`.
- Version: `1.0`.
- Declared executable: `AppleCredentialManager`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleSEPManager`.
- Declared kernel dependency `com.apple.driver.IOSlaveProcessor`.
- Declared kernel dependency `com.apple.iokit.CoreAnalyticsFamily`.
- Declared kernel dependency `com.apple.kec.corecrypto`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### AppleCredentialManager

- `IOClass` — `"AppleCredentialManager"`
- `IOProviderClass` — `"IOResources"`
- `observed_classes` — `["AppleCredentialManager"]`

## Windows boundary

Document public interfaces and device roles. Preserve SEP authentication and key-management boundaries.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
