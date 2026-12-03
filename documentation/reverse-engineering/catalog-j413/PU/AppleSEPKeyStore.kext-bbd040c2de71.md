# AppleSEPKeyStore.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleSEPKeyStore.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleSEPKeyStore`.
- Version: `2`.
- Declared executable: `AppleSEPKeyStore`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleCredentialManager`.
- Declared kernel dependency `com.apple.driver.AppleEffaceableStorage`.
- Declared kernel dependency `com.apple.driver.AppleMobileFileIntegrity`.
- Declared kernel dependency `com.apple.driver.AppleSEPManager`.
- Declared kernel dependency `com.apple.driver.AppleUSBTDM`.
- Declared kernel dependency `com.apple.driver.IOSlaveProcessor`.
- Declared kernel dependency `com.apple.iokit.IOCryptoAcceleratorFamily`.
- Declared kernel dependency `com.apple.kec.corecrypto`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### AppleKeyStore

- `IOClass` — `"AppleKeyStore"`
- `IOProviderClass` — `"IOResources"`
- `observed_classes` — `["AppleKeyStore"]`

### AppleKeyStoreTest

- `IOClass` — `"AppleKeyStoreTest"`
- `IOProviderClass` — `"IOResources"`
- `observed_classes` — `["AppleKeyStoreTest"]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
