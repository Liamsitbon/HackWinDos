# Unsupported.kext

Priority **P4** · Apple runtime, app components and alternatives without J413 evidence.

Family **macos-runtime**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/System.kext/PlugIns/Unsupported.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.kpi.unsupported`.
- Version: `27.3.0`.
- Declared executable: `Unsupported`.
- Loaded kernel ID: yes.
- Kernel fileset entry: no.
- Bundle manifest: `Info.plist`.

## Dependencies and matching

No kernel dependency listed in the collected metadata.

## Windows boundary

This is an Apple runtime or extension host component. Any equivalent Windows feature belongs to its corresponding Windows API or service.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
