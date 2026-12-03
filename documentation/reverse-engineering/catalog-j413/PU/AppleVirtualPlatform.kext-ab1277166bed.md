# AppleVirtualPlatform.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleVirtualPlatform.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleVirtualPlatform`.
- Version: `1`.
- Declared executable: `AppleVirtualPlatform`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.driver.AppleCallbackPowerSource`.
- Declared kernel dependency `com.apple.driver.AppleMobileFileIntegrity`.
- Declared kernel dependency `com.apple.driver.AppleVirtIO`.
- Declared kernel dependency `com.apple.iokit.AppleVirtIOStorage`.
- Declared kernel dependency `com.apple.iokit.IOAccessoryManager`.
- Declared kernel dependency `com.apple.iokit.IOCryptoAcceleratorFamily`.
- Declared kernel dependency `com.apple.iokit.IOHIDFamily`.
- Declared kernel dependency `com.apple.iokit.IOPCIFamily`.
- Declared kernel dependency `com.apple.iokit.IOSerialFamily`.
- Declared kernel dependency `com.apple.iokit.IOStorageFamily`.
- Declared kernel dependency `com.apple.iokit.IOUSBDeviceFamily`.
- Declared kernel dependency `com.apple.kec.corecrypto`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### ApplePL031RTC

- `IOClass` — `"ApplePL031RTC"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"ARM,pl031"`
- `observed_classes` — `[]`

### ApplePSCI

- `IOClass` — `"ApplePSCI"`
- `IOProviderClass` — `"IOPlatformDevice"`
- `IONameMatch` — `"ARM,psci"`
- `observed_classes` — `[]`

### AppleVirtIOUSBConfiguration

- `IOClass` — `"AppleVirtIOUSBConfiguration"`
- `IOProviderClass` — `"AppleVirtIOTransport"`
- `observed_classes` — `[]`

### AppleVirtIOUSBDeviceController

- `IOClass` — `"AppleVirtIOUSBDeviceController"`
- `IOProviderClass` — `"AppleVirtIOUSBConfiguration"`
- `observed_classes` — `[]`

### AppleVirtIOUSBPCITransport

- `IOClass` — `"AppleVirtIOPCITransport"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IOPCIPrimaryMatch` — `"0x1a01106b 0x1a04106b"`
- `observed_classes` — `[]`

### AppleVirtualPlatformARMPE

- `IOClass` — `"AppleVirtualPlatformARMPE"`
- `IOProviderClass` — `"IOPlatformExpertDevice"`
- `IONameMatch` — `"AppleVirtualPlatformARM"`
- `observed_classes` — `[]`

### AppleVirtualPlatformHIDBridge

- `IOClass` — `"AppleVirtualPlatformHIDBridge"`
- `IOProviderClass` — `"AppleVirtIOTransport"`
- `observed_classes` — `[]`

### AppleVirtualPlatformHIDEventDriver

- `IOClass` — `"AppleVirtualPlatformHIDEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### AppleVirtualPlatformHostInfo

- `IOClass` — `"AppleVirtualPlatformHostInfo"`
- `IOProviderClass` — `"AppleVirtualPlatformARMPE"`
- `observed_classes` — `[]`

### AppleVirtualPlatformIO

- `IOClass` — `"AppleVirtualPlatformIO"`
- `IOProviderClass` — `"IOPlatformDevice"`
- `IONameMatch` — `"arm-io,vmapple1"`
- `observed_classes` — `[]`

### AppleVirtualPlatformIdentityService

- `IOClass` — `"AppleVirtualPlatformIdentityService"`
- `IOProviderClass` — `"AppleVirtualPlatformIdentityMessenger"`
- `observed_classes` — `[]`

### AppleVirtualPlatformIdentityVirtioMessenger

- `IOClass` — `"AppleVirtualPlatformIdentityVirtioMessenger"`
- `IOProviderClass` — `"AppleVirtIOTransport"`
- `observed_classes` — `[]`

### AppleVirtualPlatformIdentityVirtioMessengerTransport

- `IOClass` — `"AppleVirtIOPCITransport"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IOPCIPrimaryMatch` — `"0x1a0c106b"`
- `observed_classes` — `[]`

### AppleVirtualPlatformPCIE

- `IOClass` — `"AppleVirtualPlatformPCIE"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"pcie,vmapple1"`
- `observed_classes` — `[]`

### AppleVirtualPlatformPowerButtons

- `IOClass` — `"AppleVirtualPlatformButtons"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"ARM,pl061"`
- `IOPropertyMatchKeys` — `["role"]`
- `observed_classes` — `[]`

### AppleVirtualPlatformPowerSource

- `IOClass` — `"AppleVirtualPlatformPowerSource"`
- `IOProviderClass` — `"AppleVirtIOTransport"`
- `observed_classes` — `[]`

### AppleVirtualPlatformPowerSourceTransport

- `IOClass` — `"AppleVirtIOPCITransport"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IOPCIPrimaryMatch` — `"0x1a07106b"`
- `observed_classes` — `[]`

### AppleVirtualPlatformProvisioningService

- `IOClass` — `"AppleVirtualPlatformProvisioningService"`
- `IOProviderClass` — `"AppleVirtualPlatformProvisioningMessenger"`
- `observed_classes` — `[]`

### AppleVirtualPlatformProvisioningVirtioMessenger

- `IOClass` — `"AppleVirtualPlatformProvisioningMessenger"`
- `IOProviderClass` — `"AppleVirtIOTransport"`
- `observed_classes` — `[]`

### AppleVirtualPlatformProvisioningVirtioMessengerTransport

- `IOClass` — `"AppleVirtIOPCITransport"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IOPCIPrimaryMatch` — `"0x1a11106b"`
- `observed_classes` — `[]`

### AppleVirtualPlatformRTC

- `IOClass` — `"AppleVirtualPlatformRTC"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"avp,rtc"`
- `observed_classes` — `[]`

### AppleVirtualPlatformSealedRegisters

- `IOClass` — `"AppleVirtualPlatformSealedRegisters"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"avp,sealed-registers"`
- `observed_classes` — `[]`

### AppleVirtualPlatformXART

- `IOClass` — `"AppleVirtualPlatformXART"`
- `IOProviderClass` — `"IOResources"`
- `observed_classes` — `[]`

### AppleVirtualUSBPort

- `IOClass` — `"AppleVirtualUSBPort"`
- `IOProviderClass` — `"IOPlatformDevice"`
- `IONameMatch` — `"port-virtual-1"`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
