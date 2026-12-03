# cddafs.fs

Priority **P2** · Filesystem access and daily-use hardware.

Family **filesystems**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Filesystems/cddafs.fs`.
- Component kind: `fs`.
- Bundle identifier: `com.apple.filesystems.util.cddafs`.
- Version: `2.6.1`.
- Declared executable: `unavailable`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

No kernel dependency listed in the collected metadata.

## Windows boundary

Identify the filesystem or helper role. For APFS image access, start with the repository's read-only userspace tool.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
