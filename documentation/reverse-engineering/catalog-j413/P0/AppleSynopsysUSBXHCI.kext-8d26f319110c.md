# AppleSynopsysUSBXHCI.kext

Priority **P0** · Windows boot and platform contracts.

Family **boot-usb**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/IOUSBHostFamily.kext/Contents/PlugIns/AppleSynopsysUSBXHCI.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.usb.AppleSynopsysUSBXHCI`.
- Version: `1`.
- Declared executable: `AppleSynopsysUSBXHCI`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.driver.AppleEmbeddedUSBHost`.
- Declared kernel dependency `com.apple.driver.AppleTypeCPhy`.
- Declared kernel dependency `com.apple.driver.usb.AppleUSBCommon`.
- Declared kernel dependency `com.apple.driver.usb.AppleUSBXHCI`.
- Declared kernel dependency `com.apple.iokit.IOAccessoryManager`.
- Declared kernel dependency `com.apple.iokit.IOPortFamily`.
- Declared kernel dependency `com.apple.iokit.IOUSBHostFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### AppleT8027USBXHCI

- `IOClass` — `"AppleT8027USBXHCI"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"usb-drd,t8027"`
- `observed_classes` — `[]`

### AppleT8030USBXHCI

- `IOClass` — `"AppleT8030USBXHCI"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"usb-drd,t8030"`
- `observed_classes` — `[]`

### AppleT8101USBXHCI

- `IOClass` — `"AppleT8101USBXHCI"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"usb-drd,t8101"`
- `observed_classes` — `[]`

### AppleT8130USBXHCI

- `IOClass` — `"AppleT8130USBXHCI"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"usb-drd,t8130"`
- `observed_classes` — `[]`

### AppleT8140USBXHCI

- `IOClass` — `"AppleT8140USBXHCI"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"usb-drd,t8140"`
- `observed_classes` — `[]`

### AppleT8150USBXHCI

- `IOClass` — `"AppleT8150USBXHCI"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"usb-drd,t8150"`
- `observed_classes` — `[]`

### AppleT8160USBXHCI

- `IOClass` — `"AppleT8160USBXHCI"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"usb-drd,t8160"`
- `observed_classes` — `[]`

## Windows boundary

UEFI xHCI and storage discovery first. Windows inbox xHCI, hub, storage and HID require a compatible runtime handoff.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
