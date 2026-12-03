# AppleUSBLightningAdapter.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleUSBLightningAdapter.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleUSBLightningAdapter`.
- Version: `1`.
- Declared executable: `AppleUSBLightningAdapter`.
- Loaded kernel ID: no.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleUVDM`.
- Declared kernel dependency `com.apple.iokit.IOAccessoryManager`.
- Declared kernel dependency `com.apple.iokit.IOUSBHostFamily`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.

### A2868-EmbeddedUSB

- `IOClass` — `"AppleUSBLightningAdapterBOS"`
- `IOProviderClass` — `"AppleEmbeddedUSBDevice"`
- `observed_classes` — `[]`

### A2868-PD

- `IOClass` — `"AppleUSBLightningAdapter"`
- `IOProviderClass` — `"AppleUVDMEndpoint"`
- `IOPropertyMatchKeys` — `["Protocol ID"]`
- `observed_classes` — `[]`

### A2868-USB

- `IOClass` — `"AppleUSBLightningAdapterBOS"`
- `IOProviderClass` — `"IOUSBHostDevice"`
- `observed_classes` — `[]`

### A2869-USB

- `IOClass` — `"AppleUSBLightningAdapterBOS"`
- `IOProviderClass` — `"IOUSBHostDevice"`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
