# AppleThunderboltNHI.kext

Priority **P3** · Additional hardware to investigate.

Family **media-accessories**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleThunderboltNHI.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleThunderboltNHI`.
- Version: `7.2.81`.
- Declared executable: `AppleThunderboltNHI`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleGPIOICController`.
- Declared kernel dependency `com.apple.driver.IODARTFamily`.
- Declared kernel dependency `com.apple.iokit.IOAccessoryManager`.
- Declared kernel dependency `com.apple.iokit.IOPCIFamily`.
- Declared kernel dependency `com.apple.iokit.IOPortFamily`.
- Declared kernel dependency `com.apple.iokit.IOThunderboltFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.

### AppleThunderboltNHI_t8103

- `IOClass` — `"AppleThunderboltHALType5"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"acio"`
- `observed_classes` — `["AppleThunderboltHALType5"]`

### AppleThunderboltNHI_v2

- `IOClass` — `"AppleThunderboltHALType7"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"acio,v2"`
- `observed_classes` — `[]`

## Windows boundary

Identify the service/provider and hardware transport before selecting an inbox driver or device-specific runtime model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
