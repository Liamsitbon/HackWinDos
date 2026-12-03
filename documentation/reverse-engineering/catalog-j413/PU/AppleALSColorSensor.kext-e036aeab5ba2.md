# AppleALSColorSensor.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleALSColorSensor.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleALSColorSensor`.
- Version: `1.0.0d1`.
- Declared executable: `AppleALSColorSensor`.
- Loaded kernel ID: yes.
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

### AppleCT711

- `IOClass` — `"AppleCT711"`
- `IOProviderClass` — `"AppleARMIICDevice"`
- `IONameMatch` — `["als,ct711", "als,tcs3490"]`
- `observed_classes` — `[]`

### AppleSPUCT709

- `IOClass` — `"AppleSPUCT709"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### AppleSPUCT720

- `IOClass` — `"AppleSPUCT720"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### AppleSPUCT721

- `IOClass` — `"AppleSPUCT721"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### AppleSPUCT724

- `IOClass` — `"AppleSPUCT724"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### AppleSPUCT725

- `IOClass` — `"AppleSPUCT725"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### AppleSPUCT726

- `IOClass` — `"AppleSPUCT726"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### AppleSPUVD6286

- `IOClass` — `"AppleSPUVD6286"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `["AppleSPUVD6286"]`

### AppleSPUVD6287

- `IOClass` — `"AppleSPUVD6287"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### AppleSPUVL628

- `IOClass` — `"AppleSPUVL628"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### AppleTCS3490

- `IOClass` — `"AppleTCS3490"`
- `IOProviderClass` — `"AppleARMIICDevice"`
- `IONameMatch` — `["als,tcs3490", "als,ct709"]`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
