# AppleEmbeddedLightSensor.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleEmbeddedLightSensor.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleEmbeddedLightSensor`.
- Version: `1.0.0d1`.
- Declared executable: `AppleEmbeddedLightSensor`.
- Loaded kernel ID: no.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.EXBrightCalibrationConsumer`.
- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.driver.AppleSPU`.
- Declared kernel dependency `com.apple.iokit.IOHIDFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### AppleCT720

- `IOClass` — `"AppleCT720"`
- `IOProviderClass` — `"AppleARMIICDevice"`
- `IONameMatch` — `["als,ct720"]`
- `observed_classes` — `[]`

### AppleCT809

- `IOClass` — `"AppleCT809"`
- `IOProviderClass` — `"AppleARMIICDevice"`
- `IONameMatch` — `["als,ct817", "als,ct809"]`
- `observed_classes` — `[]`

### AppleSPUCT817

- `IOClass` — `"AppleSPUCT817"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
