# AppleHPM.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleHPM.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleHPM`.
- Version: `3.4.4`.
- Declared executable: `AppleHPM`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.driver.AppleSMC`.
- Declared kernel dependency `com.apple.iokit.IOAVFamily`.
- Declared kernel dependency `com.apple.iokit.IOAccessoryManager`.
- Declared kernel dependency `com.apple.iokit.IODisplayPortFamily`.
- Declared kernel dependency `com.apple.iokit.IOPortFamily`.
- Declared kernel dependency `com.apple.iokit.IOThunderboltFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### AppleHCPMDevice

- `IOClass` — `"AppleHCPM"`
- `IOProviderClass` — `"AppleARMIICDevice"`
- `IONameMatch` — `"usbc,HCPM"`
- `observed_classes` — `[]`

### AppleHPMARMSPMIType1

- `IOClass` — `"AppleHPMARMSPMI"`
- `IOProviderClass` — `"AppleARMSPMIDevice"`
- `IONameMatch` — `"usbc,spmi"`
- `observed_classes` — `[]`

### AppleHPMARMSPMIType2

- `IOClass` — `"AppleHPMARMSPMI"`
- `IOProviderClass` — `"AppleARMSPMIDevice"`
- `IONameMatch` — `"usbc,sn201202x,spmi"`
- `observed_classes` — `[]`

### AppleHPMBusController

- `IOClass` — `"AppleHPMBusController"`
- `IOProviderClass` — `"AppleARMIICDevice"`
- `IONameMatch` — `"usbc,manager"`
- `observed_classes` — `["AppleHPMBusController"]`

### AppleHPMBusDevice

- `IOClass` — `"AppleHPMARMI2C"`
- `IOProviderClass` — `"AppleHPMBusDevice"`
- `observed_classes` — `["AppleHPMARMI2C"]`

### AppleHPMI2CType1

- `IOClass` — `"AppleHPMARMI2C"`
- `IOProviderClass` — `"AppleARMIICDevice"`
- `IONameMatch` — `"usbc,cd3215"`
- `observed_classes` — `["AppleHPMARMI2C"]`

### AppleHPMI2CType2

- `IOClass` — `"AppleHPMARMI2C"`
- `IOProviderClass` — `"AppleARMIICDevice"`
- `IONameMatch` — `"usbc,cd3217"`
- `observed_classes` — `["AppleHPMARMI2C"]`

### AppleHPMI2CType3

- `IOClass` — `"AppleHPMARMI2C"`
- `IOProviderClass` — `"AppleARMIICDevice"`
- `IONameMatch` — `"usbc,sn201202x,iic"`
- `observed_classes` — `["AppleHPMARMI2C"]`

### AppleHPMIECS

- `IOClass` — `"AppleHPMIECS"`
- `IOProviderClass` — `"IOThunderboltIECSNub"`
- `observed_classes` — `[]`

### AppleHPMInterfaceType10

- `IOClass` — `"AppleHPMInterfaceType10"`
- `IOProviderClass` — `"AppleHPMDeviceHAL"`
- `observed_classes` — `[]`

### AppleHPMInterfaceType11

- `IOClass` — `"AppleHPMInterfaceType11"`
- `IOProviderClass` — `"AppleHPMDeviceHAL"`
- `observed_classes` — `[]`

### AppleHPMInterfaceType18

- `IOClass` — `"AppleHPMInterfaceType18"`
- `IOProviderClass` — `"AppleHPMDeviceHAL"`
- `observed_classes` — `[]`

### AppleTCControllerAssignableTransport

- `IOClass` — `"AppleTCControllerAssignableTransport"`
- `IOProviderClass` — `"AppleHPMDevice"`
- `observed_classes` — `[]`

### AppleTCControllerSingleTransport

- `IOClass` — `"AppleTCControllerSingleTransport"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"hpmSingleTransport"`
- `observed_classes` — `[]`

### AppleTCControllerType10

- `IOClass` — `"AppleTCControllerType10"`
- `IOProviderClass` — `"AppleHPMDevice"`
- `observed_classes` — `["AppleTCControllerType10"]`

### AppleTCControllerType11

- `IOClass` — `"AppleTCControllerType11"`
- `IOProviderClass` — `"AppleHPMDevice"`
- `observed_classes` — `["AppleTCControllerType11"]`

### AppleTCControllerType14

- `IOClass` — `"AppleTCControllerType14"`
- `IOProviderClass` — `"AppleHPMDevice"`
- `observed_classes` — `[]`

### AppleTCControllerType15

- `IOClass` — `"AppleTCControllerType15"`
- `IOProviderClass` — `"AppleHPMDevice"`
- `observed_classes` — `[]`

### AppleTCControllerType2

- `IOClass` — `"AppleTCControllerType2"`
- `IOProviderClass` — `"AppleHPMDevice"`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
