# AppleANXDPTX.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleANXDPTX.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleANXDPTX`.
- Version: `1`.
- Declared executable: `AppleANXDPTX`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.iokit.IOAVFamily`.
- Declared kernel dependency `com.apple.iokit.IODisplayPortFamily`.
- Declared kernel dependency `com.apple.iokit.IOHDCPFamily`.
- Declared kernel dependency `com.apple.iokit.IOMobileGraphicsFamily`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### AppleS8000DPTXController

- `IOClass` — `"AppleS8000DPTXController"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"displayport,s8000"`
- `observed_classes` — `[]`

### AppleS8000LPDPTXPHY

- `IOClass` — `"AppleS8000LPDPTXPHY"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"lpdp-phy,s8000"`
- `observed_classes` — `[]`

### AppleS8001DPTXController

- `IOClass` — `"AppleS8001DPTXController"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"displayport,s8001"`
- `observed_classes` — `[]`

### AppleS8001LPDPTXPHY

- `IOClass` — `"AppleS8001LPDPTXPHY"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"lpdp-phy,s8001"`
- `observed_classes` — `[]`

### AppleS8003LPDPTXPHY

- `IOClass` — `"AppleS8003LPDPTXPHY"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"lpdp-phy,s8003"`
- `observed_classes` — `[]`

### AppleT7000DPTXController

- `IOClass` — `"AppleT7000DPTXController"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"displayport,t7000"`
- `observed_classes` — `[]`

### AppleT7000LPDPTXPHY

- `IOClass` — `"AppleT7000LPDPTXPHY"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"lpdp-phy,t7000"`
- `observed_classes` — `[]`

### AppleT8010DPTXController

- `IOClass` — `"AppleT8010DPTXController"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"displayport,t8010"`
- `observed_classes` — `[]`

### AppleT8010LPDPTXPHY

- `IOClass` — `"AppleT8010LPDPTXPHY"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"lpdp-phy,t8010"`
- `observed_classes` — `[]`

### AppleT8011DPTXController

- `IOClass` — `"AppleT8011DPTXController"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"displayport,t8011"`
- `observed_classes` — `[]`

### AppleT8011LPDPTXPHY

- `IOClass` — `"AppleT8011LPDPTXPHY"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"lpdp-phy,t8011"`
- `observed_classes` — `[]`

### AppleT8015DPTXController

- `IOClass` — `"AppleT8015DPTXController"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"displayport,t8015"`
- `observed_classes` — `[]`

### AppleT8015LPDPTXPHY

- `IOClass` — `"AppleT8015LPDPTXPHY"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"lpdp-phy,t8015"`
- `observed_classes` — `[]`

### AppleT8020DPTXController

- `IOClass` — `"AppleT8020DPTXController"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"displayport,t8020"`
- `observed_classes` — `[]`

### AppleT8020LPDPTXPHY

- `IOClass` — `"AppleT8020LPDPTXPHY"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"lpdp-phy,t8020"`
- `observed_classes` — `[]`

### AppleT8027DPTXController

- `IOClass` — `"AppleT8027DPTXController"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"displayport,t8027"`
- `observed_classes` — `[]`

### AppleT8027LPDPTXPHY

- `IOClass` — `"AppleT8027LPDPTXPHY"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"displayport-phy,t8027"`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
