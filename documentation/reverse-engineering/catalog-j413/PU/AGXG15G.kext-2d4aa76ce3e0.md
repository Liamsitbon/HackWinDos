# AGXG15G.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AGXG15G.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.AGXG15G`.
- Version: `363.5.5`.
- Declared executable: `AGXG15G`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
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

### AGXG15G

- `IOClass` — `"AGXAcceleratorG15G"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["gpu,t8132", "gpu,t8015", "gpu,t8027", "gpu,t8030", "gpu,t8103", "gpu,t8122"]`
- `observed_classes` — `[]`

### AGXG15G_A0

- `IOClass` — `"AGXAcceleratorG15G_A0"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["gpu,t8132", "gpu,t8015", "gpu,t8027", "gpu,t8030", "gpu,t8103", "gpu,t8122"]`
- `observed_classes` — `[]`

### AGXG15G_B0

- `IOClass` — `"AGXAcceleratorG15G_B0"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["gpu,t8132", "gpu,t8015", "gpu,t8027", "gpu,t8030", "gpu,t8103", "gpu,t8122"]`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
