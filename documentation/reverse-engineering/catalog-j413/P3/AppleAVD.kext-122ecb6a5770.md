# AppleAVD.kext

Priority **P3** · Additional hardware to investigate.

Family **media-accessories**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleAVD.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleAVD`.
- Version: `996`.
- Declared executable: `AppleAVD`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.driver.FairPlayIOKit`.
- Declared kernel dependency `com.apple.iokit.CoreAnalyticsFamily`.
- Declared kernel dependency `com.apple.iokit.IOSurface`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### s5l8920x

- `IOClass` — `"AppleAVD"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["avd,s5l8920x", "avd,t8020", "avd,t8030", "avd,t8101", "avd,t8103"]`
- `observed_classes` — `["AppleAVD"]`

## Windows boundary

Identify the service/provider and hardware transport before selecting an inbox driver or device-specific runtime model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
