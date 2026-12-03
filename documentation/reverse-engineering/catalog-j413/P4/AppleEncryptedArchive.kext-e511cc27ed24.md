# AppleEncryptedArchive.kext

Priority **P4** · Apple runtime, app components and alternatives without J413 evidence.

Family **macos-runtime**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleEncryptedArchive.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.kec.AppleEncryptedArchive`.
- Version: `1`.
- Declared executable: `AppleEncryptedArchive`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.kec.corecrypto`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.

## Windows boundary

This is an Apple runtime or extension host component. Any equivalent Windows feature belongs to its corresponding Windows API or service.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
