# AppleMCA2_T8112.kext

Priority **P0** · Windows boot and platform contracts.

Family **platform**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleMCA2_T8112.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleMCA2-T8112`.
- Version: `1110.2`.
- Declared executable: `AppleMCA2_T8112`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.driver.AppleAudioClockLibs`.
- Declared kernel dependency `com.apple.driver.AppleEmbeddedAudioLibs`.
- Declared kernel dependency `com.apple.driver.AppleIISController`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### AppleLEAPController_T8112

- `IOClass` — `"AppleLEAPController_T8112"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["alc,t8112"]`
- `observed_classes` — `["AppleLEAPController_T8112"]`

### AppleMCA2Cluster_T8112

- `IOClass` — `"AppleMCA2Cluster_T8112"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["mcaCluster,t8112"]`
- `observed_classes` — `["AppleMCA2Cluster_T8112"]`

### AppleMCA2Switch_T8112

- `IOClass` — `"AppleMCA2Switch"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["mca-switch,t8112"]`
- `observed_classes` — `["AppleMCA2Switch"]`

## Windows boundary

Verify the J413 ADT, m1n1 handoff and Mu ACPI resources. Establish DMA, IRQ and power ownership at the platform layer.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
