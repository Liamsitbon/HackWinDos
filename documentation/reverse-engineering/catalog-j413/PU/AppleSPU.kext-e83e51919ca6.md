# AppleSPU.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleSPU.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleSPU`.
- Version: `1`.
- Declared executable: `AppleSPU`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleA7IOP`.
- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.driver.AppleFirmwareUpdateKext`.
- Declared kernel dependency `com.apple.driver.IOSlaveProcessor`.
- Declared kernel dependency `com.apple.driver.RTBuddy`.
- Declared kernel dependency `com.apple.iokit.CoreAnalyticsFamily`.
- Declared kernel dependency `com.apple.iokit.IOHIDFamily`.
- Declared kernel dependency `com.apple.iokit.IOReportFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.

###  AppleSPUFastpathDriver

- `IOClass` — `"AppleSPUFastpathDriver"`
- `IOProviderClass` — `"AppleSPUFastpathInterface"`
- `observed_classes` — `[]`

### AppleAOPSMCDriver

- `IOClass` — `"AppleAOPSMCDriver"`
- `IOProviderClass` — `"AppleSPUAppInterface"`
- `IONameMatch` — `["smc-control"]`
- `observed_classes` — `[]`

### AppleLVBOOST

- `IOClass` — `"AppleLVBOOST"`
- `IOProviderClass` — `"AppleA7IOPNub"`
- `IONameMatch` — `["iop-spu-nub", "iop-aop-nub"]`
- `observed_classes` — `[]`

### AppleSPU

- `IOClass` — `"AppleSPU"`
- `IOProviderClass` — `"RTBuddyEndpointService"`
- `IONameMatch` — `["AOPEndpoint1", "AOPEndpoint2", "AOPEndpoint3", "AOPEndpoint4", "AOPEndpoint5", "AOPEndpoint6", "AOPEndpoint7", "AOPEndpoint8", "AOPEndpoint9", "AOPEndpoint10", "AOPEndpoint11", "AOPEndpoint12", "AOPEndpoint13", "AOPEndpoint14", "AOPEndpoint15", "AOPEndpoint16", "AOPEndpoint17", "AOPEndpoint18", "AOPEndpoint19", "AOPEndpoint20", "AOPEndpoint21", "AOPEndpoint22", "AOPEndpoint23", "AOPEndpoint24", "AOPEndpoint25", "AOPEndpoint26", "AOPEndpoint27", "AOPEndpoint28", "AOPEndpoint29", "AOPEndpoint30", "AOPEndpoint31", "AOPEndpoint32", "SPUEndpoint1", "SPUEndpoint2", "SPUEndpoint3", "SPUEndpoint4", "SPUEndpoint5", "SPUEndpoint6", "SPUEndpoint7", "SPUEndpoint8", "SPUEndpoint9", "SPUEndpoint10", "SPUEndpoint11", "SPUEndpoint12", "SPUEndpoint13", "SPUEndpoint14", "SPUEndpoint15", "SPUEndpoint16", "SPU2Endpoint1", "SPU2Endpoint2", "SPU2Endpoint3", "SPU2Endpoint4", "SPU2Endpoint5", "SPU2Endpoint6", "SPU2Endpoint7", "SPU2Endpoint8", "SPU2Endpoint9", "SPU2Endpoint10", "SPU2Endpoint11", "SPU2Endpoint12", "SPU2Endpoint13", "SPU2Endpoint14", "SPU2Endpoint15", "SPU2Endpoint16"]`
- `observed_classes` — `["AppleSPU"]`

### AppleSPUALSSealionAccessoryDriver

- `IOClass` — `"AppleSPUALSSealionAccessoryDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### AppleSPUALSSealionDriver

- `IOClass` — `"AppleSPUALSSealionDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### AppleSPUALSSunfishDriver

- `IOClass` — `"AppleSPUALSSunfishDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### AppleSPUAONPTDDriver

- `IOClass` — `"AppleSPUAONPTDDriver"`
- `IOProviderClass` — `"AppleSPUAppInterface"`
- `IONameMatch` — `["aon-ptd"]`
- `observed_classes` — `[]`

### AppleSPUAppDriver

- `IOClass` — `"AppleSPUAppDriver"`
- `IOProviderClass` — `"AppleSPUAppInterface"`
- `IONameMatch` — `["SPUApp"]`
- `observed_classes` — `["AppleSPUAppDriver"]`

### AppleSPUBattChannelDriver

- `IOClass` — `"AppleSPUBattChannelDriver"`
- `IOProviderClass` — `"AppleSPUAppInterface"`
- `IONameMatch` — `["batt-adc"]`
- `observed_classes` — `[]`

### AppleSPUBoraUartDriver

- `IOClass` — `"AppleSPUBoraUartDriver"`
- `IOProviderClass` — `"AppleSPUAppInterface"`
- `IONameMatch` — `["bora-uart"]`
- `observed_classes` — `[]`

### AppleSPUButtonDriver

- `IOClass` — `"AppleSPUButtonDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### AppleSPUControl

- `IOClass` — `"AppleSPUControl"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["multi-touch", "opal"]`
- `observed_classes` — `[]`

### AppleSPUDCPDriver

- `IOClass` — `"AppleSPUDCPDriver"`
- `IOProviderClass` — `"AppleSPUAppInterface"`
- `IONameMatch` — `["dcp-control"]`
- `observed_classes` — `[]`

### AppleSPUDispADCDriver

- `IOClass` — `"AppleSPUDispADCDriver"`
- `IOProviderClass` — `"AppleSPUAppInterface"`
- `IONameMatch` — `["disp-adc"]`
- `observed_classes` — `[]`

### AppleSPUFirmwareService-AOP

- `IOClass` — `"AppleSPUFirmwareService"`
- `IOProviderClass` — `"RTBuddyService"`
- `IOPropertyMatchKeys` — `["role"]`
- `observed_classes` — `["AppleSPUFirmwareService"]`

### AppleSPUFirmwareService-SPU

- `IOClass` — `"AppleSPUFirmwareService"`
- `IOProviderClass` — `"RTBuddyService"`
- `IOPropertyMatchKeys` — `["role"]`
- `observed_classes` — `["AppleSPUFirmwareService"]`

### AppleSPUFirmwareService-SPU2

- `IOClass` — `"AppleSPUFirmwareService"`
- `IOProviderClass` — `"RTBuddyService"`
- `IOPropertyMatchKeys` — `["role"]`
- `observed_classes` — `["AppleSPUFirmwareService"]`

### AppleSPUGNSSDriver

- `IOClass` — `"AppleSPUGNSSDriver"`
- `IOProviderClass` — `"AppleSPUAppInterface"`
- `IONameMatch` — `["gnss"]`
- `observed_classes` — `[]`

### AppleSPUGestureDriver

- `IOClass` — `"AppleSPUGestureDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### AppleSPUGpioUnplugDriver

- `IOClass` — `"AppleSPUGpioUnplugDriver"`
- `IOProviderClass` — `"AppleSPUInterface"`
- `IONameMatch` — `["romeo", "juliet", "lanai_l", "lanai_r"]`
- `observed_classes` — `[]`

### AppleSPUGrimaldiDriver

- `IOClass` — `"AppleSPUGrimaldiDriver"`
- `IOProviderClass` — `"AppleSPUAppInterface"`
- `IONameMatch` — `["grimaldi-control"]`
- `observed_classes` — `[]`

### AppleSPUHIDDevice

- `IOClass` — `"AppleSPUHIDDevice"`
- `IOProviderClass` — `"AppleSPUHIDInterface"`
- `observed_classes` — `["AppleSPUHIDDevice"]`

### AppleSPUHIDDriver

- `IOClass` — `"AppleSPUHIDDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `["AppleSPUHIDDriver"]`

### AppleSPUHIDEventDriver

- `IOClass` — `"AppleSPUHIDEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### AppleSPUHapticsAudioDriver

- `IOClass` — `"AppleSPUHapticsAudioDriver"`
- `IOProviderClass` — `"AppleSPUInterface"`
- `IONameMatch` — `["aop-haptics-audio"]`
- `observed_classes` — `[]`

### AppleSPUHapticsManagerDriver

- `IOClass` — `"AppleSPUHapticsManagerDriver"`
- `IOProviderClass` — `"AppleSPUInterface"`
- `IONameMatch` — `["aop-haptics-manager"]`
- `observed_classes` — `[]`

### AppleSPULogDriver

- `IOClass` — `"AppleSPULogDriver"`
- `IOProviderClass` — `"AppleSPUAppDriver"`
- `observed_classes` — `[]`

### AppleSPULogFirmwareDriver

- `IOClass` — `"AppleSPULogFirmwareDriver"`
- `IOProviderClass` — `"AppleSPUInterface"`
- `IONameMatch` — `["AOP_log"]`
- `observed_classes` — `[]`

### AppleSPUMarconiControl

- `IOClass` — `"AppleSPUMarconiControl"`
- `IOProviderClass` — `"AppleSPUAppInterface"`
- `IONameMatch` — `["aop-marconi-bt-control"]`
- `observed_classes` — `[]`

### AppleSPUMesaDriver

- `IOClass` — `"AppleSPUMesaDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### AppleSPUPDMCLKDriver

- `IOClass` — `"AppleSPUPDMCLKDriver"`
- `IOProviderClass` — `"AppleSPUInterface"`
- `IONameMatch` — `["pdmclk"]`
- `observed_classes` — `[]`

### AppleSPUProfileDriver

- `IOClass` — `"AppleSPUProfileDriver"`
- `IOProviderClass` — `"AppleSPUAppDriver"`
- `observed_classes` — `["AppleSPUProfileDriver"]`

### AppleSPUProfileFirmwareDriver

- `IOClass` — `"AppleSPUProfileFirmwareDriver"`
- `IOProviderClass` — `"AppleSPUInterface"`
- `IONameMatch` — `["AOP_profile"]`
- `observed_classes` — `[]`

### AppleSPUSmartCoverDriver

- `IOClass` — `"AppleSPUSmartCoverDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### AppleSPUTimesyncV1

- `IOClass` — `"AppleSPUTimesyncV1"`
- `IOProviderClass` — `"AppleA7IOPNub"`
- `IONameMatch` — `"iop-spu-nub"`
- `observed_classes` — `[]`

### AppleSPUTimesyncV2

- `IOClass` — `"AppleSPUTimesyncV2"`
- `IOProviderClass` — `"AppleA7IOPNub"`
- `IONameMatch` — `["iop-aop-nub"]`
- `observed_classes` — `["AppleSPUTimesyncV2"]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
