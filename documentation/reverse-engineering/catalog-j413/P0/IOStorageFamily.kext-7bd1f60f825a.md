# IOStorageFamily.kext

Priority **P0** · Windows boot and platform contracts.

Family **boot-storage**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/IOStorageFamily.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.iokit.IOStorageFamily`.
- Version: `2.1`.
- Declared executable: `IOStorageFamily`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### IOAppleLabelScheme

- `IOClass` — `"IOAppleLabelScheme"`
- `IOProviderClass` — `"IOMedia"`
- `observed_classes` — `[]`

### IOApplePartitionScheme

- `IOClass` — `"IOApplePartitionScheme"`
- `IOProviderClass` — `"IOMedia"`
- `observed_classes` — `[]`

### IOBlockStorageDriver

- `IOClass` — `"IOBlockStorageDriver"`
- `IOProviderClass` — `"IOBlockStorageDevice"`
- `IOPropertyMatchKeys` — `["device-type"]`
- `observed_classes` — `["IOBlockStorageDriver"]`

### IOFDiskPartitionScheme

- `IOClass` — `"IOFDiskPartitionScheme"`
- `IOProviderClass` — `"IOMedia"`
- `IOPropertyMatchKeys` — `["Whole"]`
- `observed_classes` — `[]`

### IOGUIDPartitionScheme

- `IOClass` — `"IOGUIDPartitionScheme"`
- `IOProviderClass` — `"IOMedia"`
- `IOPropertyMatchKeys` — `["Whole"]`
- `observed_classes` — `["IOGUIDPartitionScheme"]`

### IOMediaBSDClient

- `IOClass` — `"IOMediaBSDClient"`
- `IOProviderClass` — `"IOMedia"`
- `observed_classes` — `["IOMediaBSDClient"]`

## Windows boundary

Confirm which controller is visible to WinPE and which layer owns ANS queues, DMA and reset. Check the existing NVMe bridge before considering Storport work.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
