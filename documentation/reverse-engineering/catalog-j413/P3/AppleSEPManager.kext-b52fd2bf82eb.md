# AppleSEPManager.kext

Priority **P3** · Additional hardware to investigate.

Family **security-hardware**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleSEPManager.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleSEPManager`.
- Version: `1.0.1`.
- Declared executable: `AppleSEPManager`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleA7IOP`.
- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.driver.IODARTFamily`.
- Declared kernel dependency `com.apple.driver.IOSlaveProcessor`.
- Declared kernel dependency `com.apple.kec.corecrypto`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### A7IOPNub

- `IOClass` — `"AppleSEPManager"`
- `IOProviderClass` — `"AppleA7IOPNub"`
- `IONameMatch` — `"iop-nub,sep"`
- `observed_classes` — `["AppleSEPManager"]`

### ARTRequestsDevice

- `IOClass` — `"AppleSEPARTRequestsService"`
- `IOProviderClass` — `"AppleSEPDeviceService"`
- `IONameMatch` — `"sep-endpoint,artr"`
- `observed_classes` — `[]`

### ARTService

- `IOClass` — `"AppleSEPARTService"`
- `IOProviderClass` — `"AppleSEPManager"`
- `observed_classes` — `[]`

### ARTStorageDevice

- `IOClass` — `"AppleSEPARTStorageService"`
- `IOProviderClass` — `"AppleSEPDeviceService"`
- `IONameMatch` — `"sep-endpoint,arts"`
- `observed_classes` — `[]`

### DebugDevice

- `IOClass` — `"AppleSEPDebugService"`
- `IOProviderClass` — `"AppleSEPDeviceService"`
- `IONameMatch` — `"sep-endpoint,debu"`
- `observed_classes` — `[]`

### HiloDevice

- `IOClass` — `"AppleSEPHiloService"`
- `IOProviderClass` — `"AppleSEPDeviceService"`
- `IONameMatch` — `"sep-endpoint,hilo"`
- `observed_classes` — `[]`

### IntelIOP

- `IOClass` — `"AppleSEPIntelIOP"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IONameMatch` — `"SEPM"`
- `observed_classes` — `[]`

### IntelIOPNub

- `IOClass` — `"AppleSEPManager"`
- `IOProviderClass` — `"AppleSEPIntelIOPNub"`
- `IONameMatch` — `"iop-nub,sep"`
- `observed_classes` — `["AppleSEPManager"]`

### LoggingDevice

- `IOClass` — `"AppleSEPLoggerService"`
- `IOProviderClass` — `"AppleSEPDeviceService"`
- `IONameMatch` — `"sep-endpoint,log"`
- `observed_classes` — `[]`

### PairingDevice

- `IOClass` — `"AppleSEPPairing"`
- `IOProviderClass` — `"AppleSEPDeviceService"`
- `IONameMatch` — `"sep-endpoint,pair"`
- `observed_classes` — `[]`

### TestingDevice

- `IOClass` — `"AppleSEPTestingService"`
- `IOProviderClass` — `"AppleSEPDeviceService"`
- `IONameMatch` — `"sep-endpoint,unit"`
- `observed_classes` — `[]`

### xARTMasterDevice

- `IOClass` — `"AppleSEPXARTService"`
- `IOProviderClass` — `"AppleSEPDeviceService"`
- `IONameMatch` — `"sep-endpoint,xarm"`
- `observed_classes` — `["AppleSEPXARTService"]`

### xARTSlaveDevice

- `IOClass` — `"AppleSEPXARTService"`
- `IOProviderClass` — `"AppleSEPDeviceService"`
- `IONameMatch` — `"sep-endpoint,xars"`
- `observed_classes` — `["AppleSEPXARTService"]`

## Windows boundary

Document public interfaces and device roles. Preserve SEP authentication and key-management boundaries.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
