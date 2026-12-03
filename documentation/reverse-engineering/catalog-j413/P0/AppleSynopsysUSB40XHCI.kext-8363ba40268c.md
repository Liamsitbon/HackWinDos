# AppleSynopsysUSB40XHCI.kext

Priority **P0** · Windows boot and platform contracts.

Family **boot-usb**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/IOUSBHostFamily.kext/Contents/PlugIns/AppleSynopsysUSB40XHCI.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.usb.AppleSynopsysUSB40XHCI`.
- Version: `1`.
- Declared executable: `AppleSynopsysUSB40XHCI`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.driver.AppleEmbeddedUSBHost`.
- Declared kernel dependency `com.apple.driver.usb.AppleSynopsysUSBXHCI`.
- Declared kernel dependency `com.apple.driver.usb.AppleUSBCommon`.
- Declared kernel dependency `com.apple.driver.usb.AppleUSBXHCI`.
- Declared kernel dependency `com.apple.iokit.IOAccessoryManager`.
- Declared kernel dependency `com.apple.iokit.IOPortFamily`.
- Declared kernel dependency `com.apple.iokit.IOThunderboltFamily`.
- Declared kernel dependency `com.apple.iokit.IOUSBHostFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### AppleT6000USBXHCI

- `IOClass` — `"AppleT6000USBXHCI"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"usb-drd,t6000"`
- `observed_classes` — `[]`

### AppleT8103USBXHCI

- `IOClass` — `"AppleT8103USBXHCI"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"usb-drd,t8103"`
- `observed_classes` — `[]`

### AppleT8112USBXHCI

- `IOClass` — `"AppleT8112USBXHCI"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"usb-drd,t8112"`
- `observed_classes` — `["AppleT8112USBXHCI"]`

### AppleT8122USBXHCI

- `IOClass` — `"AppleT8122USBXHCI"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"usb-drd,t8122"`
- `observed_classes` — `[]`

### AppleT8132USBXHCI

- `IOClass` — `"AppleT8132USBXHCI"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"usb-drd,t8132"`
- `observed_classes` — `[]`

### AppleT8142USBXHCI

- `IOClass` — `"AppleT8142USBXHCI"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"usb-drd,t8142"`
- `observed_classes` — `[]`

### AppleT8152USBXHCI

- `IOClass` — `"AppleT8152USBXHCI"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"usb-drd,t8152"`
- `observed_classes` — `[]`

## Windows boundary

UEFI xHCI and storage discovery first. Windows inbox xHCI, hub, storage and HID require a compatible runtime handoff.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
