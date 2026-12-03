# AppleEmbeddedTempSensor.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleEmbeddedTempSensor.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleEmbeddedTempSensor`.
- Version: `1.0.0`.
- Declared executable: `AppleEmbeddedTempSensor`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.iokit.IOHIDFamily`.
- Declared kernel dependency `com.apple.iokit.IOReportFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### AMCTempSensor

- `IOClass` — `"AMCTempSensor"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"amctempsensor,s5l8960x"`
- `observed_classes` — `[]`

### AppleDieTempController

- `IOClass` — `"AppleDieTempController"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["dietempctl,s5l8960x", "dietempctl,t7000", "dietempctl,t7001", "dietempctl,s8000", "dietempctl,t8010", "dietempctl,t8012", "dietempctl,t8015", "dietempctl,t8020", "dietempctl,t8027", "dietempctl,t8030", "dietempctl,t8004", "dietempctl,t8006"]`
- `observed_classes` — `[]`

### ApplePMGRTempSensor

- `IOClass` — `"ApplePMGRTempSensor"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"tempsensor,s5l8945x"`
- `observed_classes` — `[]`

### AppleSCCTempSensor

- `IOClass` — `"AppleSCCTempSensor"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"scctempsensor,s5l8950x"`
- `observed_classes` — `[]`

### AppleSocHot

- `IOClass` — `"AppleSocHot"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"sochot,s5l8955x"`
- `observed_classes` — `[]`

### AppleT700XTempSensor

- `IOClass` — `"AppleT700XTempSensor"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["tempsensor,t7000", "tempsensor,t7001", "tempsensor,s8000", "tempsensor,t8010", "tempsensor,t8012", "tempsensor,t8006"]`
- `observed_classes` — `[]`

### AppleT8015TempSensor

- `IOClass` — `"AppleT8015TempSensor"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["tempsensor,t8015", "tempsensor,t8020", "tempsensor,t8027", "tempsensor,t8030"]`
- `observed_classes` — `[]`

### AppleT8020MTRTempSensor

- `IOClass` — `"AppleT8020MTRTempSensor"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["mtrtempsensor,t8020"]`
- `observed_classes` — `[]`

### AppleVTempDispatcher

- `IOClass` — `"AppleVTempDispatcher"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["vtempctl,t8010", "vtempctl,s8003", "vtempctl,s8001", "vtempctl,s8000", "vtempctl,t8015", "vtempctl,t8020", "vtempctl,t8027", "vtempctl,t8030", "vtempctl,t8006"]`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
