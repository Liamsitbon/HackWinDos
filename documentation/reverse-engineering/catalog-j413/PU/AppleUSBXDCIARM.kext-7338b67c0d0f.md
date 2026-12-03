# AppleUSBXDCIARM.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/IOUSBDeviceFamily.kext/Contents/PlugIns/AppleUSBXDCIARM.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleUSBXDCIARM`.
- Version: `1.0`.
- Declared executable: `AppleUSBXDCIARM`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.driver.AppleTypeCPhy`.
- Declared kernel dependency `com.apple.driver.AppleUSBXDCI`.
- Declared kernel dependency `com.apple.driver.usb.AppleUSBCommon`.
- Declared kernel dependency `com.apple.iokit.IOAccessoryManager`.
- Declared kernel dependency `com.apple.iokit.IOPortFamily`.
- Declared kernel dependency `com.apple.iokit.IOUSBDeviceFamily`.
- Declared kernel dependency `com.apple.iokit.IOUSBHostFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.

### AppleT8027USBXDCI

- `IOClass` — `"AppleT8027USBXDCI"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"usb-drd,t8027"`
- `observed_classes` — `[]`

### AppleT8030USBXDCI

- `IOClass` — `"AppleT8030USBXDCI"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"usb-drd,t8030"`
- `observed_classes` — `[]`

### AppleT8103USBXDCI

- `IOClass` — `"AppleT8103USBXDCI"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"usb-drd,t8103"`
- `observed_classes` — `[]`

### AppleT8112USBXDCI

- `IOClass` — `"AppleT8112USBXDCI"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"usb-drd,t8112"`
- `observed_classes` — `["AppleT8112USBXDCI"]`

### AppleT8122USBXDCI

- `IOClass` — `"AppleT8122USBXDCI"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"usb-drd,t8122"`
- `observed_classes` — `[]`

### AppleT8130USBXDCI

- `IOClass` — `"AppleT8130USBXDCI"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"usb-drd,t8130"`
- `observed_classes` — `[]`

### AppleT8132USBXDCI

- `IOClass` — `"AppleT8132USBXDCI"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"usb-drd,t8132"`
- `observed_classes` — `[]`

### AppleT8140USBXDCI

- `IOClass` — `"AppleT8140USBXDCI"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"usb-drd,t8140"`
- `observed_classes` — `[]`

### AppleT8142USBXDCI

- `IOClass` — `"AppleT8142USBXDCI"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"usb-drd,t8142"`
- `observed_classes` — `[]`

### AppleT8150USBXDCI

- `IOClass` — `"AppleT8150USBXDCI"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"usb-drd,t8150"`
- `observed_classes` — `[]`

### AppleT8152USBXDCI

- `IOClass` — `"AppleT8152USBXDCI"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"usb-drd,t8152"`
- `observed_classes` — `[]`

### AppleT8160USBXDCI

- `IOClass` — `"AppleT8160USBXDCI"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"usb-drd,t8160"`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
