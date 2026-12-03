# AppleThunderboltDPInAdapter.kext

Priority **P3** · Additional hardware to investigate.

Family **media-accessories**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleThunderboltDPAdapters.kext/Contents/PlugIns/AppleThunderboltDPInAdapter.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleThunderboltDPInAdapter`.
- Version: `8.5.1`.
- Declared executable: `AppleThunderboltDPInAdapter`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleThunderboltDPAdapterFamily`.
- Declared kernel dependency `com.apple.iokit.IOThunderboltFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.

### AppleThunderboltDPInAdapter

- `IOClass` — `"AppleThunderboltDPInAdapter"`
- `IOProviderClass` — `"IOThunderboltPort"`
- `observed_classes` — `[]`

### AppleThunderboltDPInAdapterBase

- `IOClass` — `"AppleThunderboltDPInAdapterBase"`
- `IOProviderClass` — `"IOThunderboltPort"`
- `observed_classes` — `[]`

### AppleThunderboltDPInAdapterOS

- `IOClass` — `"AppleThunderboltDPInAdapterOS"`
- `IOProviderClass` — `"IOThunderboltPort"`
- `observed_classes` — `["AppleThunderboltDPInAdapterOS"]`

### AppleThunderboltDPInAdapterOS2

- `IOClass` — `"AppleThunderboltDPInAdapterOS2"`
- `IOProviderClass` — `"IOThunderboltPort"`
- `observed_classes` — `[]`

### AppleThunderboltDPOutAdapterCM

- `IOClass` — `"AppleThunderboltDPInAdapterCM"`
- `IOProviderClass` — `"IOThunderboltPort"`
- `observed_classes` — `[]`

## Windows boundary

Identify the service/provider and hardware transport before selecting an inbox driver or device-specific runtime model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
