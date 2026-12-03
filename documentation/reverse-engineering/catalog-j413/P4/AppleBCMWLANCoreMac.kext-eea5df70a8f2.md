# AppleBCMWLANCoreMac.kext

Priority **P4** · Apple runtime, app components and alternatives without J413 evidence.

Family **unqualified-variant**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleBCMWLANCoreMac.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleBCMWLANCoreMac`.
- Version: `1.0.0`.
- Declared executable: `AppleBCMWLANCoreMac`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleMobileFileIntegrity`.
- Declared kernel dependency `com.apple.driver.AppleOLYHALMac`.
- Declared kernel dependency `com.apple.driver.IOImageLoader`.
- Declared kernel dependency `com.apple.driver.corecapture`.
- Declared kernel dependency `com.apple.driver.mDNSOffloadUserClient`.
- Declared kernel dependency `com.apple.iokit.CoreAnalyticsFamily`.
- Declared kernel dependency `com.apple.iokit.IO80211Family`.
- Declared kernel dependency `com.apple.iokit.IONetworkingFamily`.
- Declared kernel dependency `com.apple.iokit.IOPCIFamily`.
- Declared kernel dependency `com.apple.iokit.IOSerialFamily`.
- Declared kernel dependency `com.apple.iokit.IOSkywalkFamily`.
- Declared kernel dependency `com.apple.iokit.IOTimeSyncFamily`.
- Declared kernel dependency `com.apple.kec.corecrypto`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### AppleBCMWLAN PCIe

- `IOClass` — `"AppleBCMWLANCore"`
- `IOProviderClass` — `"AppleBCMWLANBusInterfacePCIe"`
- `observed_classes` — `[]`

## Windows boundary

Confirm board, chip and provider before assigning this inactive variant to the J413 hardware path.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
