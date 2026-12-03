# AppleMobileFileIntegrity.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleMobileFileIntegrity.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleMobileFileIntegrity`.
- Version: `1.0.5`.
- Declared executable: `AppleMobileFileIntegrity`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.iokit.CoreAnalyticsFamily`.
- Declared kernel dependency `com.apple.kec.corecrypto`.
- Declared kernel dependency `com.apple.kext.CoreTrust`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.dsep`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.
- Declared kernel dependency `com.apple.security.AppleImage4`.
- Declared kernel dependency `com.apple.security.Image4`.

### AppleMobileFileIntegrity

- `IOClass` — `"AppleMobileFileIntegrity"`
- `IOProviderClass` — `"IOResources"`
- `observed_classes` — `["AppleMobileFileIntegrity"]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
