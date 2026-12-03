# AppleDiskImagesUDIFDiskImage.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/IOHDIXController.kext/Contents/PlugIns/AppleDiskImagesUDIFDiskImage.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.DiskImages.UDIFDiskImage`.
- Version: `493.0.0`.
- Declared executable: `AppleDiskImagesUDIFDiskImage`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.DiskImages`.
- Declared kernel dependency `com.apple.driver.DiskImages.KernelBacked`.
- Declared kernel dependency `com.apple.iokit.IOStorageFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### KDIUDIFDiskImage

- `IOClass` — `"KDIUDIFDiskImage"`
- `IOProviderClass` — `"KDIUDIFEncoding"`
- `observed_classes` — `[]`

### KDIUDIFEncoding

- `IOClass` — `"KDIUDIFEncoding"`
- `IOProviderClass` — `"KDIBackingStore"`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
