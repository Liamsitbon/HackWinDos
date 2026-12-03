# AppleSDXC.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleSDXC.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleSDXC`.
- Version: `3.6.0`.
- Declared executable: `AppleSDXC`.
- Loaded kernel ID: no.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.driver.AppleEmbeddedPCIE`.
- Declared kernel dependency `com.apple.iokit.IOAccessoryManager`.
- Declared kernel dependency `com.apple.iokit.IOPCIFamily`.
- Declared kernel dependency `com.apple.iokit.IOReportFamily`.
- Declared kernel dependency `com.apple.iokit.IOStorageFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.

### AppleSDXC

- `IOClass` — `"AppleSDXC"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IONameMatch` — `["pci17a0,9755"]`
- `observed_classes` — `[]`

### AppleSDXCBlockStorageDevice

- `IOClass` — `"AppleSDXCBlockStorageDevice"`
- `IOProviderClass` — `"AppleSDXCSlot"`
- `observed_classes` — `[]`

### AppleSDXCSDDetect

- `IOClass` — `"AppleSDXCSDDetect"`
- `IOProviderClass` — `"IOPlatformDevice"`
- `IONameMatch` — `"pcie-sdreader-helper"`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
