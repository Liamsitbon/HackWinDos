# AppleTriStar.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleTriStar.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleTriStar`.
- Version: `1.0.0`.
- Declared executable: `AppleTriStar`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.iokit.IOAccessoryManager`.
- Declared kernel dependency `com.apple.iokit.IOPortFamily`.
- Declared kernel dependency `com.apple.iokit.IOReportFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### AppleCBTL1610Companion

- `IOClass` — `"AppleCBTL1610Companion"`
- `IOProviderClass` — `"AppleARMIICDevice"`
- `IONameMatch` — `["tristar-companion,cbtl1610"]`
- `observed_classes` — `[]`

### AppleHydraBuiltIn

- `IOClass` — `"AppleHydraBuiltIn"`
- `IOProviderClass` — `"AppleARMIICDevice"`
- `IONameMatch` — `["tristar,cbtl1612"]`
- `observed_classes` — `[]`

### AppleKrakenBuiltIn

- `IOClass` — `"AppleKrakenBuiltIn"`
- `IOProviderClass` — `"AppleARMIICDevice"`
- `IONameMatch` — `["tristar,cbtl1614"]`
- `observed_classes` — `[]`

### AppleTriStar2BuiltIn

- `IOClass` — `"AppleTriStarBuiltIn"`
- `IOProviderClass` — `"AppleARMIICDevice"`
- `IONameMatch` — `["tristar,cbtl1610"]`
- `observed_classes` — `[]`

### AppleTriStarBuiltIn

- `IOClass` — `"AppleTriStarBuiltIn"`
- `IOProviderClass` — `"AppleARMIICDevice"`
- `IONameMatch` — `["tristar,ths7383", "tristar,cbtl1608"]`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
