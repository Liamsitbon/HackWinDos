# apfs.kext

Priority **P2** · Filesystem access and daily-use hardware.

Family **filesystems**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/apfs.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.filesystems.apfs`.
- Version: `3288.60.11`.
- Declared executable: `apfs`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleEffaceableStorage`.
- Declared kernel dependency `com.apple.iokit.CoreAnalyticsFamily`.
- Declared kernel dependency `com.apple.iokit.IOStorageFamily`.
- Declared kernel dependency `com.apple.kec.corecrypto`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.dsep`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.
- Declared kernel dependency `com.apple.security.Image4`.

### AppleAPFSContainer

- `IOClass` — `"AppleAPFSContainer"`
- `IOProviderClass` — `"IOMedia"`
- `observed_classes` — `["AppleAPFSContainer"]`

### AppleAPFSContainerScheme

- `IOClass` — `"AppleAPFSContainerScheme"`
- `IOProviderClass` — `"IOMedia"`
- `observed_classes` — `["AppleAPFSContainerScheme"]`

### AppleAPFSContainerSchemeWholeDisk

- `IOClass` — `"AppleAPFSContainerScheme"`
- `IOProviderClass` — `"IOMedia"`
- `observed_classes` — `["AppleAPFSContainerScheme"]`

### AppleAPFSDiags

- `IOClass` — `"AppleAPFSContainerScheme"`
- `IOProviderClass` — `"IOMedia"`
- `observed_classes` — `["AppleAPFSContainerScheme"]`

### AppleAPFSMediaBSDClient

- `IOClass` — `"AppleAPFSMediaBSDClient"`
- `IOProviderClass` — `"AppleAPFSMedia"`
- `observed_classes` — `["AppleAPFSMediaBSDClient"]`

### AppleAPFSRecovery

- `IOClass` — `"AppleAPFSContainerScheme"`
- `IOProviderClass` — `"IOMedia"`
- `observed_classes` — `["AppleAPFSContainerScheme"]`

### AppleAPFSVolumeBSDClient

- `IOClass` — `"AppleAPFSVolumeBSDClient"`
- `IOProviderClass` — `"AppleAPFSVolume"`
- `observed_classes` — `["AppleAPFSVolumeBSDClient"]`

### com.apple.filesystems.apfs

- `IOClass` — `"com_apple_filesystems_apfs"`
- `IOProviderClass` — `"IOResources"`
- `observed_classes` — `["com_apple_filesystems_apfs"]`

## Windows boundary

Identify the filesystem or helper role. For APFS image access, start with the repository's read-only userspace tool.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
