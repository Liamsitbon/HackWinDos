# AppleUSBECM.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleUSBECM.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.usb.cdc.ecm`.
- Version: `5.0.0`.
- Declared executable: `AppleUSBECM`.
- Loaded kernel ID: no.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleUSBHostMergeProperties`.
- Declared kernel dependency `com.apple.driver.usb.cdc`.
- Declared kernel dependency `com.apple.driver.usb.networking`.
- Declared kernel dependency `com.apple.iokit.IONetworkingFamily`.
- Declared kernel dependency `com.apple.iokit.IOUSBHostFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.

### AppleUSBECMControl

- `IOClass` — `"AppleUSBECMControl"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### AppleUSBECMData0

- `IOClass` — `"AppleUSBECMData"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### AppleUSBECMData6

- `IOClass` — `"AppleUSBECMDataNC"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
