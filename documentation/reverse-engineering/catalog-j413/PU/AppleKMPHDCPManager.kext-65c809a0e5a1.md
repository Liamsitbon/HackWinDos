# AppleKMPHDCPManager.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleKMPHDCPManager.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleKMPHDCPManager`.
- Version: `1.0.1`.
- Declared executable: `AppleKMPHDCPManager`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleKMPKext`.
- Declared kernel dependency `com.apple.driver.AppleSEPHDCPManager`.
- Declared kernel dependency `com.apple.iokit.IOHDCPFamily`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.

### AppleKMPHDCPManager

- `IOClass` — `"AppleKMPHDCPManager"`
- `IOProviderClass` — `"AppleKMPEndpointService"`
- `IONameMatch` — `"kmp-endpoint,hdcp"`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
