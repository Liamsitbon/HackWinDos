# AppleAuthCP.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleAuthCP.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleAuthCP`.
- Version: `1.0.0`.
- Declared executable: `AppleAuthCP`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.driver.AppleSMC`.
- Declared kernel dependency `com.apple.iokit.IOAccessoryManager`.
- Declared kernel dependency `com.apple.iokit.IOPortFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### AppleAuthCPAID

- `IOClass` — `"AppleAuthCPAID"`
- `IOProviderClass` — `"IOAccessoryDock9Pin"`
- `observed_classes` — `[]`

### AppleAuthCPAIDIOPort

- `IOClass` — `"AppleAuthCPAID"`
- `IOProviderClass` — `"IOPortTransportAIDBus"`
- `IOPropertyMatchKeys` — `["ComponentType"]`
- `observed_classes` — `[]`

### AppleAuthCPAIDInternal

- `IOClass` — `"AppleAuthCPAID"`
- `IOProviderClass` — `"IOAccessoryIDBusTransport"`
- `observed_classes` — `[]`

### AppleAuthCPAIDOrion

- `IOClass` — `"AppleAuthCPAID"`
- `IOProviderClass` — `"IOAccessoryManagerOrion"`
- `observed_classes` — `[]`

### AppleAuthCPDock

- `IOClass` — `"AppleAuthCPDock"`
- `IOProviderClass` — `"IOAccessoryManager"`
- `IOPropertyMatchKeys` — `["IOAccessoryManagerPortAuthentication"]`
- `observed_classes` — `["AppleAuthCPDock"]`

### AppleAuthCPHSAID

- `IOClass` — `"AppleAuthCPHSAID"`
- `IOProviderClass` — `"IOAccessoryManagerHSAID"`
- `observed_classes` — `[]`

### AppleAuthCPI2C

- `IOClass` — `"AppleAuthCPI2C"`
- `IOProviderClass` — `"AppleARMIICDevice"`
- `IONameMatch` — `["authcp,2c"]`
- `observed_classes` — `[]`

### AppleAuthCPMGAID

- `IOClass` — `"AppleAuthCPMGAID"`
- `IOProviderClass` — `"IOAccessoryDock9Pin"`
- `observed_classes` — `[]`

### AppleAuthCPRelay

- `IOClass` — `"AppleAuthCPRelay"`
- `IOProviderClass` — `"AppleAuthCPRelayInterface"`
- `observed_classes` — `[]`

### Area51AuthSMCRelayInterface

- `IOClass` — `"Area51AuthSMCRelayInterface"`
- `IOProviderClass` — `"AppleSMCInterface"`
- `IONameMatch` — `["area51"]`
- `observed_classes` — `[]`

### MogulAuthI2CRelayInterface

- `IOClass` — `"MogulAuthI2CRelayInterface"`
- `IOProviderClass` — `"AppleARMIICDevice"`
- `IONameMatch` — `["mogul,a1222"]`
- `observed_classes` — `[]`

### MogulAuthSMCRelayInterface

- `IOClass` — `"MogulAuthSMCRelayInterface"`
- `IOProviderClass` — `"AppleSMCInterface"`
- `IONameMatch` — `["mogul,a1222"]`
- `observed_classes` — `[]`

### RoswellAuthI2CRelayInterface

- `IOClass` — `"RoswellAuthI2CRelayInterface"`
- `IOProviderClass` — `"AppleARMIICDevice"`
- `IONameMatch` — `["roswell"]`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
