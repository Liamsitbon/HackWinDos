# AppleMesaSEPDriver.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleMesaSEPDriver.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleMesaSEPDriver`.
- Version: `100.99`.
- Declared executable: `AppleMesaSEPDriver`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.driver.AppleBiometricSensor`.
- Declared kernel dependency `com.apple.driver.AppleSEPManager`.
- Declared kernel dependency `com.apple.driver.AppleSMC`.
- Declared kernel dependency `com.apple.driver.AppleTrustedAccessory`.
- Declared kernel dependency `com.apple.driver.IOSlaveProcessor`.
- Declared kernel dependency `com.apple.iokit.AppleSEPGenericTransfer`.
- Declared kernel dependency `com.apple.iokit.IOBiometricFamily`.
- Declared kernel dependency `com.apple.iokit.IOHIDFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### AppleMesaAccessory

- `IOClass` — `"AppleMesaAccessory"`
- `IOProviderClass` — `"AppleTrustedAccessory"`
- `IOPropertyMatchKeys` — `["AccessoryReady", "DeviceUsagePairs", "VendorID"]`
- `observed_classes` — `[]`

### AppleMesaSEPDriver

- `IOClass` — `"AppleMesaSEPDriver"`
- `IOProviderClass` — `"AppleSEPDeviceService"`
- `IONameMatch` — `"sep-endpoint,sbio"`
- `observed_classes` — `["AppleMesaSEPDriver"]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
