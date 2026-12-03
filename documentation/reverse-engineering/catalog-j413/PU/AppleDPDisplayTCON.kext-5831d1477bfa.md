# AppleDPDisplayTCON.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleDPDisplayTCON.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleDPDisplayTCON`.
- Version: `1`.
- Declared executable: `AppleDPDisplayTCON`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.driver.AppleFirmwareKit`.
- Declared kernel dependency `com.apple.iokit.IOAVFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### AppleDCPTCON

- `IOClass` — `"AppleDCPTCON"`
- `IOProviderClass` — `"AFKEndpointInterface"`
- `IOPropertyMatchKeys` — `["EPICName"]`
- `observed_classes` — `[]`

### AppleParadeDP815TCON

- `IOClass` — `"AppleParadeDP815TCON"`
- `IOProviderClass` — `"AppleARMIICDevice"`
- `IONameMatch` — `"parade,DP815"`
- `observed_classes` — `[]`

### AppleParadeDP825TCON

- `IOClass` — `"AppleParadeDP825TCON"`
- `IOProviderClass` — `"AppleARMIICDevice"`
- `IONameMatch` — `"parade,DP825"`
- `observed_classes` — `[]`

### AppleParadeDP835TCONI2C

- `IOClass` — `"AppleParadeDP835TCONI2C"`
- `IOProviderClass` — `"AppleARMIICDevice"`
- `IONameMatch` — `"parade,DP835"`
- `observed_classes` — `[]`

### AppleParadeDP835TCONI2CPLS

- `IOClass` — `"AppleParadeDP835TCONI2CPLS"`
- `IOProviderClass` — `"AppleARMIICDevice"`
- `IONameMatch` — `"parade,DP835PLS"`
- `observed_classes` — `[]`

### AppleParadeDP835TCONI2CTps65177

- `IOClass` — `"AppleParadeDP835TCONI2CTps65177"`
- `IOProviderClass` — `"AppleARMIICDevice"`
- `IONameMatch` — `"parade,DP835Tps65177"`
- `observed_classes` — `[]`

### AppleParadeDP835TCONSPI

- `IOClass` — `"AppleParadeDP835TCONSPI"`
- `IOProviderClass` — `"AppleARMSPIDevice"`
- `IONameMatch` — `"parade,DP835"`
- `observed_classes` — `[]`

### AppleParadeDP855TCONI2C

- `IOClass` — `"AppleParadeDP855TCON"`
- `IOProviderClass` — `"AppleARMIICDevice"`
- `IONameMatch` — `"parade,DP855"`
- `observed_classes` — `["AppleParadeDP855TCON"]`

### AppleParadeDP855TCONSPI

- `IOClass` — `"AppleParadeDP855TCON"`
- `IOProviderClass` — `"AppleARMSPIDevice"`
- `IONameMatch` — `"parade,DP855"`
- `observed_classes` — `["AppleParadeDP855TCON"]`

### AppleParadeDP865TCONSPI

- `IOClass` — `"AppleParadeDP865TCONSPI"`
- `IOProviderClass` — `"AppleARMSPIDevice"`
- `IONameMatch` — `"parade,DP865"`
- `observed_classes` — `[]`

### AppleSamsungIxoraTCONSPI

- `IOClass` — `"AppleSamsungIxoraTCON"`
- `IOProviderClass` — `"AppleARMSPIDevice"`
- `IONameMatch` — `"samsung,IXORA"`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
