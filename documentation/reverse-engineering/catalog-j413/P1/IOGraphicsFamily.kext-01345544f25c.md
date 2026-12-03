# IOGraphicsFamily.kext

Priority **P1** · Built-in input, graphics and coprocessor transport.

Family **display-gpu**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/IOGraphicsFamily.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.iokit.IOGraphicsFamily`.
- Version: `600`.
- Declared executable: `IOGraphicsFamily`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.iokit.IOPCIFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### AppleBacklightDisplay

- `IOClass` — `"AppleBacklightDisplay"`
- `IOProviderClass` — `"IODisplayConnect"`
- `observed_classes` — `[]`

### AppleDisplay

- `IOClass` — `"AppleDisplay"`
- `IOProviderClass` — `"IODisplayConnect"`
- `observed_classes` — `[]`

### IODisplayWrangler

- `IOClass` — `"IODisplayWrangler"`
- `IOProviderClass` — `"IOResources"`
- `observed_classes` — `["IODisplayWrangler"]`

## Windows boundary

Qualify DCP scanout separately from G14G rendering. WDDM needs the matching firmware, UAT mappings, queues/fences and user-mode driver.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
