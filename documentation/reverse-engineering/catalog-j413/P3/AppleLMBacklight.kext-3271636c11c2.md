# AppleLMBacklight.kext

Priority **P3** · Additional hardware to investigate.

Family **media-accessories**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleLMBacklight.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleLMBacklight`.
- Version: `1`.
- Declared executable: `AppleLMBacklight`.
- Loaded kernel ID: no.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### AppleLMBacklight

- `IOClass` — `"AppleLMBacklight"`
- `IOProviderClass` — `"AppleARMIICDevice"`
- `IONameMatch` — `["backlight,lm3534", "backlight,lm3539", "backlight,lp8559", "backlight,lm36923"]`
- `observed_classes` — `[]`

### AppleSPMIBacklight

- `IOClass` — `"AppleSPMIBacklight"`
- `IOProviderClass` — `"AppleARMSPMIDevice"`
- `IONameMatch` — `["pmu,d2483", "pmu,d2652"]`
- `observed_classes` — `[]`

## Windows boundary

Identify the service/provider and hardware transport before selecting an inbox driver or device-specific runtime model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
