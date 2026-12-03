# AppleT7000USBOTGDevice.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/IOUSBDeviceFamily.kext/Contents/PlugIns/AppleT7000USBOTGDevice.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleT7000USBOTGDevice`.
- Version: `1.0.0d1`.
- Declared executable: `AppleT7000USBOTGDevice`.
- Loaded kernel ID: no.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.driver.AppleTypeCPhy`.
- Declared kernel dependency `com.apple.driver.usb.AppleUSBCommon`.
- Declared kernel dependency `com.apple.iokit.IOAccessoryManager`.
- Declared kernel dependency `com.apple.iokit.IOPortFamily`.
- Declared kernel dependency `com.apple.iokit.IOUSBDeviceFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.

### AppleT7000USBOTG3Device

- `IOClass` — `"AppleT7000USBOTG3Device"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"usb-otg,t7000"`
- `observed_classes` — `[]`

### AppleT8103USBOTG3Device

- `IOClass` — `"AppleT8103USBOTG3Device"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"usb-otg,t8103"`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
