# AppleD1972PMU.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleD1972PMU.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleD1972PMU`.
- Version: `1.0.1`.
- Declared executable: `AppleD1972PMU`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPMU`.
- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.driver.AppleDialogPMU`.
- Declared kernel dependency `com.apple.driver.AppleEmbeddedTempSensor`.
- Declared kernel dependency `com.apple.iokit.IOHIDFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### PMU

- `IOClass` — `"AppleD1972PMU"`
- `IOProviderClass` — `"AppleARMIICDevice"`
- `IONameMatch` — `["pmu,d1972", "pmu,d2013"]`
- `observed_classes` — `[]`

### PMURTC

- `IOClass` — `"AppleD1972PMURTC"`
- `IOProviderClass` — `"AppleD1972PMU"`
- `observed_classes` — `[]`

### PMUWatchDogTimer

- `IOClass` — `"AppleD1972PMUWatchDogTimer"`
- `IOProviderClass` — `"AppleD1972PMU"`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
