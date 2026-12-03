# AGXG14G.kext

Priority **P1** · Built-in input, graphics and coprocessor transport.

Family **display-gpu**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AGXG14G.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.AGXG14G`.
- Version: `363.5.5`.
- Declared executable: `AGXG14G`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.driver.AppleMobileFileIntegrity`.
- Declared kernel dependency `com.apple.driver.RTBuddy`.
- Declared kernel dependency `com.apple.iokit.CoreAnalyticsFamily`.
- Declared kernel dependency `com.apple.iokit.IOGPUFamily`.
- Declared kernel dependency `com.apple.iokit.IOReportFamily`.
- Declared kernel dependency `com.apple.iokit.IOSurface`.
- Declared kernel dependency `com.apple.kec.Libm`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### AGXArmFirmwareMapper

- `IOClass` — `"AGXArmFirmwareMapper"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"iommu-mapper,gfx"`
- `observed_classes` — `["AGXArmFirmwareMapper"]`

### AGXG14G

- `IOClass` — `"AGXAcceleratorG14G"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["gpu,t8015", "gpu,t8027", "gpu,t8030", "gpu,t8103", "gpu,t8110", "gpu,t8112"]`
- `observed_classes` — `["AGXAcceleratorG14G"]`

### AGXG14G_A0

- `IOClass` — `"AGXAcceleratorG14G_A0"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["gpu,t8132", "gpu,t8015", "gpu,t8027", "gpu,t8030", "gpu,t8103", "gpu,t8110", "gpu,t8112"]`
- `observed_classes` — `[]`

## Windows boundary

Qualify DCP scanout separately from G14G rendering. WDDM needs the matching firmware, UAT mappings, queues/fences and user-mode driver.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
