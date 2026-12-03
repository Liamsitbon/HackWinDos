# IONVMeFamily.kext

Priority **P0** · Windows boot and platform contracts.

Family **boot-storage**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/IONVMeFamily.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.iokit.IONVMeFamily`.
- Version: `2.1.0`.
- Declared executable: `IONVMeFamily`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleA7IOP`.
- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.driver.AppleEmbeddedPCIE`.
- Declared kernel dependency `com.apple.driver.AppleMobileFileIntegrity`.
- Declared kernel dependency `com.apple.driver.AppleNANDConfigAccess`.
- Declared kernel dependency `com.apple.driver.AppleSMC`.
- Declared kernel dependency `com.apple.driver.IOSlaveProcessor`.
- Declared kernel dependency `com.apple.driver.RTBuddy`.
- Declared kernel dependency `com.apple.iokit.IOHIDFamily`.
- Declared kernel dependency `com.apple.iokit.IOPCIFamily`.
- Declared kernel dependency `com.apple.iokit.IOStorageFamily`.
- Declared kernel dependency `com.apple.kec.corecrypto`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### AppleANS2CGNVMeController

- `IOClass` — `"AppleANS2CGNVMeController"`
- `IOProviderClass` — `"RTBuddyService"`
- `IOPropertyMatchKeys` — `["role"]`
- `observed_classes` — `[]`

### AppleANS2CGv2Controller

- `IOClass` — `"AppleANS2CGv2Controller"`
- `IOProviderClass` — `"RTBuddyService"`
- `IOPropertyMatchKeys` — `["role"]`
- `observed_classes` — `[]`

### AppleANS2DARTNVMeController

- `IOClass` — `"AppleANS2DARTNVMeController"`
- `IOProviderClass` — `"RTBuddyService"`
- `IOPropertyMatchKeys` — `["role"]`
- `observed_classes` — `[]`

### AppleANS2NVMeController

- `IOClass` — `"AppleANS2NVMeController"`
- `IOProviderClass` — `"RTBuddyService"`
- `IOPropertyMatchKeys` — `["role"]`
- `observed_classes` — `[]`

### AppleANS3CGv2Controller

- `IOClass` — `"AppleANS3CGv2Controller"`
- `IOProviderClass` — `"RTBuddyService"`
- `IOPropertyMatchKeys` — `["role"]`
- `observed_classes` — `["AppleANS3CGv2Controller"]`

### AppleANS3NVMeController

- `IOClass` — `"AppleANS3NVMeController"`
- `IOProviderClass` — `"RTBuddyService"`
- `IOPropertyMatchKeys` — `["role"]`
- `observed_classes` — `[]`

### AppleEmbeddedNVMeController

- `IOClass` — `"AppleEmbeddedNVMeController"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IOPCIClassMatch` — `"0x01800200&0xffffff00"`
- `observed_classes` — `[]`

### GenericNVMeSSD

- `IOClass` — `"IONVMeController"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IOPCIClassMatch` — `"0x01080200&0xffffff00"`
- `observed_classes` — `[]`

### NVMeSEPNotifier

- `IOClass` — `"NVMeSEPNotifier"`
- `IOProviderClass` — `"AppleSEPManager"`
- `observed_classes` — `["NVMeSEPNotifier"]`

## Windows boundary

Confirm which controller is visible to WinPE and which layer owns ANS queues, DMA and reset. Check the existing NVMe bridge before considering Storport work.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
