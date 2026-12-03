# AppleDisplayCrossbar.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleDisplayCrossbar.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleDisplayCrossbar`.
- Version: `1.0.0`.
- Declared executable: `AppleDisplayCrossbar`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.driver.AppleTypeCPhy`.
- Declared kernel dependency `com.apple.iokit.IOAVFamily`.
- Declared kernel dependency `com.apple.iokit.IOAccessoryManager`.
- Declared kernel dependency `com.apple.iokit.IODisplayPortFamily`.
- Declared kernel dependency `com.apple.iokit.IOPortFamily`.
- Declared kernel dependency `com.apple.iokit.IOThunderboltFamily`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.

### AppleATCDPAltModePort

- `IOClass` — `"AppleATCDPAltModePort"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"AAPL,atc-dpphy"`
- `IOPropertyMatchKeys` — `["port-type"]`
- `observed_classes` — `["AppleATCDPAltModePort"]`

### AppleATCDPHDMIPort

- `IOClass` — `"AppleATCDPHDMIPort"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"AAPL,atc-dpphy"`
- `IOPropertyMatchKeys` — `["port-type"]`
- `observed_classes` — `[]`

### AppleATCDPINAdapterPort

- `IOClass` — `"AppleATCDPINAdapterPort"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"AAPL,atc-dpin"`
- `observed_classes` — `["AppleATCDPINAdapterPort"]`

### AppleATCDPOUTAdapterPort

- `IOClass` — `"AppleATCDPOUTAdapterPort"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"AAPL,atc-dpout"`
- `observed_classes` — `[]`

### AppleDisplayConnectionManager

- `IOClass` — `"AppleDisplayConnectionManager"`
- `IOProviderClass` — `"AppleDisplayCrossbar"`
- `observed_classes` — `["AppleDisplayConnectionManager"]`

### AppleDisplayCrossbar

- `IOClass` — `"AppleDisplayCrossbar"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"AAPL,display-crossbar"`
- `observed_classes` — `[]`

### AppleT600XATCDPXBAR

- `IOClass` — `"AppleT600XATCDPXBAR"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["atc-dpxbar,t600x"]`
- `observed_classes` — `[]`

### AppleT600xDisplayCrossbar

- `IOClass` — `"AppleT600xDisplayCrossbar"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"display-crossbar,t600x"`
- `observed_classes` — `[]`

### AppleT602XATCDPXBAR

- `IOClass` — `"AppleT602XATCDPXBAR"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["atc-dpxbar,t602x"]`
- `observed_classes` — `[]`

### AppleT602XDPTXPort

- `IOClass` — `"AppleT602XDPTXPort"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["dptx-phy,t602x"]`
- `observed_classes` — `[]`

### AppleT602XDisplayCrossbar

- `IOClass` — `"AppleT602XDisplayCrossbar"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"display-crossbar,t602x"`
- `observed_classes` — `[]`

### AppleT603XDisplayCrossbar

- `IOClass` — `"AppleT603XDisplayCrossbar"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"display-crossbar,t603x"`
- `observed_classes` — `[]`

### AppleT604XATCDPXBAR

- `IOClass` — `"AppleT604XATCDPXBAR"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["atc-dpxbar,t604x"]`
- `observed_classes` — `[]`

### AppleT6050DPTXPort

- `IOClass` — `"AppleT6050DPTXPort"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["dptx-phy,t6050"]`
- `observed_classes` — `[]`

### AppleT6050DisplayCrossbar

- `IOClass` — `"AppleT6050DisplayCrossbar"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"display-crossbar,t6050"`
- `observed_classes` — `[]`

### AppleT8103ATCDPXBAR

- `IOClass` — `"AppleT8103ATCDPXBAR"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["atc-dpxbar,t8103"]`
- `observed_classes` — `[]`

### AppleT8112ATCDPXBAR

- `IOClass` — `"AppleT8112ATCDPXBAR"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["atc-dpxbar,t8112"]`
- `observed_classes` — `["AppleT8112ATCDPXBAR"]`

### AppleT8112DPTXPort

- `IOClass` — `"AppleT8112DPTXPort"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["dptx-phy,t8112"]`
- `observed_classes` — `[]`

### AppleT8112DisplayCrossbar

- `IOClass` — `"AppleT8112DisplayCrossbar"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"display-crossbar,t8112"`
- `observed_classes` — `["AppleT8112DisplayCrossbar"]`

### AppleT8122DPTXPort

- `IOClass` — `"AppleT8122DPTXPort"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["dptx-phy,t8122"]`
- `observed_classes` — `[]`

### AppleT8132DPTXPort

- `IOClass` — `"AppleT8132DPTXPort"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["dptx-phy,t8132"]`
- `observed_classes` — `[]`

### AppleT8132DisplayCrossbar

- `IOClass` — `"AppleT8132DisplayCrossbar"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"display-crossbar,t8132"`
- `observed_classes` — `[]`

### AppleT8142ATCDPXBAR

- `IOClass` — `"AppleT8142ATCDPXBAR"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["atc-dpxbar,t8142"]`
- `observed_classes` — `[]`

### AppleT8142DisplayCrossbar

- `IOClass` — `"AppleT8142DisplayCrossbar"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"display-crossbar,t8142"`
- `observed_classes` — `[]`

### AppleT8152DPTXPort

- `IOClass` — `"AppleT8152DPTXPort"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["dptx-phy,t8152"]`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
