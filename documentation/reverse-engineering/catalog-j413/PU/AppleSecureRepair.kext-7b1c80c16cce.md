# AppleSecureRepair.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleSecureRepair.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleSecureRepair`.
- Version: `1.0.0`.
- Declared executable: `AppleSecureRepair`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleGPIOICController`.
- Declared kernel dependency `com.apple.driver.AppleSEPManager`.
- Declared kernel dependency `com.apple.driver.IOSlaveProcessor`.
- Declared kernel dependency `com.apple.iokit.AppleSEPGenericTransfer`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.private`.

### AppleRepairSEPDriver

- `IOClass` — `"AppleRepairSEPDriver"`
- `IOProviderClass` — `"AppleSEPDeviceService"`
- `IONameMatch` — `"sep-endpoint,srep"`
- `observed_classes` — `[]`

### AppleSecureRepair

- `IOClass` — `"AppleSecureRepair"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"secure-repair,1"`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
