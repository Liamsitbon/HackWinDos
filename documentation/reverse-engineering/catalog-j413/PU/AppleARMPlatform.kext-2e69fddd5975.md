# AppleARMPlatform.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleARMPlatform.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleARMPlatform`.
- Version: `1.0.2`.
- Declared executable: `AppleARMPlatform`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.iokit.IOReportFamily`.
- Declared kernel dependency `com.apple.iokit.IOSlowAdaptiveClockingFamily`.
- Declared kernel dependency `com.apple.iokit.IOStorageFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### AppleARMBacklight

- `IOClass` — `"AppleARMBacklight"`
- `IOProviderClass` — `"IOPlatformDevice"`
- `IONameMatch` — `"backlight"`
- `observed_classes` — `["AppleARMBacklight"]`

### AppleARMBootPerf

- `IOClass` — `"AppleARMBootPerf"`
- `IOProviderClass` — `"IOResources"`
- `observed_classes` — `["AppleARMBootPerf"]`

### AppleARMCFIFlashController

- `IOClass` — `"AppleARMCFIFlashController"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"nor-flash,cfi"`
- `observed_classes` — `[]`

### AppleARMCPU

- `IOClass` — `"AppleARMCPU"`
- `IOProviderClass` — `"IOPlatformDevice"`
- `IONameMatch` — `"cpu"`
- `observed_classes` — `["AppleARMCPU"]`

### AppleARMFabricTrace

- `IOClass` — `"AppleARMFabricTrace"`
- `IOProviderClass` — `"IOService"`
- `IONameMatch` — `"gen-aft"`
- `observed_classes` — `[]`

### AppleARMI2CEEPROM

- `IOClass` — `"AppleARMI2CEEPROM"`
- `IOProviderClass` — `"AppleARMIICDevice"`
- `IONameMatch` — `"eeprom,i2c"`
- `observed_classes` — `[]`

### AppleARMLightEmUp

- `IOClass` — `"AppleARMLightEmUp"`
- `IOProviderClass` — `"IOService"`
- `IONameMatch` — `"cpu-debug-interface"`
- `observed_classes` — `["AppleARMLightEmUp"]`

### AppleARMNMI

- `IOClass` — `"AppleARMNMI"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"programmer-switch"`
- `observed_classes` — `[]`

### AppleARMNORNVRAM1

- `IOClass` — `"AppleARMNORNVRAM"`
- `IOProviderClass` — `"AppleARMNORFlashDevice"`
- `IONameMatch` — `"nvram,chrp"`
- `observed_classes` — `["AppleARMNORNVRAM"]`

### AppleARMNORNVRAM2

- `IOClass` — `"AppleARMNORNVRAM"`
- `IOProviderClass` — `"AppleARMNORFlashDevice"`
- `IONameMatch` — `"nvram,nor"`
- `observed_classes` — `["AppleARMNORNVRAM"]`

### AppleARMNORPanicLog

- `IOClass` — `"AppleARMNORPanicLog"`
- `IOProviderClass` — `"AppleARMNORFlashDevice"`
- `IONameMatch` — `"paniclog"`
- `observed_classes` — `[]`

### AppleARMPE

- `IOClass` — `"AppleARMPE"`
- `IOProviderClass` — `"IOPlatformExpertDevice"`
- `IONameMatch` — `"AppleARM"`
- `observed_classes` — `["AppleARMPE"]`

### AppleARMPWMBacklight

- `IOClass` — `"AppleARMPWMBacklight"`
- `IOProviderClass` — `"AppleARMPWMDevice"`
- `IONameMatch` — `"backlight,pwm"`
- `observed_classes` — `[]`

### AppleARMSFRManifest

- `IOClass` — `"AppleARMSFRManifest"`
- `IOProviderClass` — `"IOResources"`
- `observed_classes` — `["AppleARMSFRManifest"]`

### AppleARMSPIFlashController

- `IOClass` — `"AppleARMSPIFlashController"`
- `IOProviderClass` — `"AppleARMSPIDevice"`
- `IONameMatch` — `"nor-flash,spi"`
- `observed_classes` — `["AppleARMSPIFlashController"]`

### AppleARMSlowAdaptiveClockingManager

- `IOClass` — `"AppleARMSlowAdaptiveClockingManager"`
- `IOProviderClass` — `"IOPlatformDevice"`
- `IONameMatch` — `"sacm"`
- `observed_classes` — `["AppleARMSlowAdaptiveClockingManager"]`

### AppleARMSoftIICController

- `IOClass` — `"AppleARMSoftIICController"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"iic,soft"`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
