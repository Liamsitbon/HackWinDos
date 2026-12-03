# nfs.kext

Priority **P2** · Filesystem access and daily-use hardware.

Family **filesystems**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/nfs.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.filesystems.nfs`.
- Version: `1`.
- Declared executable: `nfs`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.kec.corecrypto`.
- Declared kernel dependency `com.apple.kext.triggers`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### com.apple.filesystems.nfs

- `IOClass` — `"com_apple_filesystems_nfs"`
- `IOProviderClass` — `"IOResources"`
- `observed_classes` — `["com_apple_filesystems_nfs"]`

## Windows boundary

Identify the filesystem or helper role. For APFS image access, start with the repository's read-only userspace tool.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
