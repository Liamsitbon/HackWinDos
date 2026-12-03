# AppleMCA2_T600x.kext

Priority **P4** · Apple runtime, app components and alternatives without J413 evidence.

Family **unqualified-variant**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleMCA2_T600x.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleMCA2-T600x`.
- Version: `1110.2`.
- Declared executable: `AppleMCA2_T600x`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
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

### AppleLEAPController_T600x

- `IOClass` — `"AppleLEAPController_T600x"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["alc,t600x"]`
- `observed_classes` — `[]`

### AppleMCA2Cluster_T600x

- `IOClass` — `"AppleMCA2Cluster_T600x"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["mcaCluster,t600x"]`
- `observed_classes` — `[]`

### AppleMCA2Switch_T600x

- `IOClass` — `"AppleMCA2Switch"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["mca-switch,t600x"]`
- `observed_classes` — `["AppleMCA2Switch"]`

## Windows boundary

Confirm board, chip and provider before assigning this inactive variant to the J413 hardware path.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
