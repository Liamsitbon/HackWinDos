# AppleUSBXHCIPCI.kext

Priority **P0** · Windows boot and platform contracts.

Family **boot-usb**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/IOUSBHostFamily.kext/Contents/PlugIns/AppleUSBXHCIPCI.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.usb.AppleUSBXHCIPCI`.
- Version: `1.2`.
- Declared executable: `AppleUSBXHCIPCI`.
- Loaded kernel ID: no.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.usb.AppleUSBCommon`.
- Declared kernel dependency `com.apple.driver.usb.AppleUSBXHCI`.
- Declared kernel dependency `com.apple.iokit.IOPCIFamily`.
- Declared kernel dependency `com.apple.iokit.IOUSBHostFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### AppleAMDUSBXHCIPCI

- `IOClass` — `"AppleAMDUSBXHCIPCI"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IOPCIPrimaryMatch` — `"0x73a41002 0x73a61002"`
- `observed_classes` — `[]`

### AppleASMedia1042USBXHCI

- `IOClass` — `"AppleASMedia1042USBXHCI"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IOPCIPrimaryMatch` — `"0x11421b21"`
- `observed_classes` — `[]`

### AppleASMediaUSBXHCI

- `IOClass` — `"AppleASMediaUSBXHCI"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IOPCIPrimaryMatch` — `"0x00001b21&0x0000ffff"`
- `IOPCIClassMatch` — `"0x0c033000"`
- `observed_classes` — `[]`

### AppleUSBXHCIAR

- `IOClass` — `"AppleUSBXHCIAR"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IOPCIPrimaryMatch` — `"0x15b68086 0x15c18086 0x15db8086 0x15d48086"`
- `observed_classes` — `[]`

### AppleUSBXHCIFL1100

- `IOClass` — `"AppleUSBXHCIFL1100"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IOPCIPrimaryMatch` — `"0x11001b73"`
- `observed_classes` — `[]`

### AppleUSBXHCIPCI

- `IOClass` — `"AppleUSBXHCIPCI"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IOPCIClassMatch` — `"0x0c033000"`
- `observed_classes` — `[]`

### AppleUSBXHCITR

- `IOClass` — `"AppleUSBXHCITR"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IOPCIPrimaryMatch` — `"0x15e98086 0x15ec8086 0x15f08086 0x0b278086"`
- `observed_classes` — `[]`

## Windows boundary

UEFI xHCI and storage discovery first. Windows inbox xHCI, hub, storage and HID require a compatible runtime handoff.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
