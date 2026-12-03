# AppleEmbeddedNewAccelerometer.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleEmbeddedNewAccelerometer.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleEmbeddedNewAccelerometer`.
- Version: `1.0.0d1`.
- Declared executable: `AppleEmbeddedNewAccelerometer`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.iokit.IOHIDFamily`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### AppleAP2DH

- `IOClass` — `"AppleAP2DH"`
- `IOProviderClass` — `"AppleARMIICDevice"`
- `IONameMatch` — `"accelerometer,ap2dh"`
- `observed_classes` — `[]`

### AppleAP3DSH

- `IOClass` — `"AppleAP3DSH"`
- `IOProviderClass` — `"AppleARMIICDevice"`
- `IONameMatch` — `"accelerometer,ap3dsh"`
- `observed_classes` — `[]`

### AppleBMA282

- `IOClass` — `"AppleBMA282"`
- `IOProviderClass` — `"AppleARMIICDevice"`
- `IONameMatch` — `"accelerometer,bma282"`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
