# AppleEmbeddedUSBXHCIPCI.kext

Priority **P0** · Windows boot and platform contracts.

Family **boot-usb**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/IOUSBHostFamily.kext/Contents/PlugIns/AppleEmbeddedUSBXHCIPCI.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.usb.AppleEmbeddedUSBXHCIPCI`.
- Version: `1`.
- Declared executable: `AppleEmbeddedUSBXHCIPCI`.
- Loaded kernel ID: no.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.driver.AppleEmbeddedPCIE`.
- Declared kernel dependency `com.apple.driver.AppleEmbeddedUSBHost`.
- Declared kernel dependency `com.apple.driver.usb.AppleSynopsysUSBXHCI`.
- Declared kernel dependency `com.apple.driver.usb.AppleUSBCommon`.
- Declared kernel dependency `com.apple.driver.usb.AppleUSBXHCI`.
- Declared kernel dependency `com.apple.driver.usb.AppleUSBXHCIPCI`.
- Declared kernel dependency `com.apple.iokit.IOPCIFamily`.
- Declared kernel dependency `com.apple.iokit.IOUSBHostFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### AppleEmbeddedUSBXHCIASMedia3142

- `IOClass` — `"AppleEmbeddedUSBXHCIASMedia3142"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IONameMatch` — `"usb-xhci,ASM3142"`
- `observed_classes` — `[]`

### AppleEmbeddedUSBXHCIFL1100

- `IOClass` — `"AppleEmbeddedUSBXHCIFL1100"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IONameMatch` — `"usb-xhci,FL1100"`
- `observed_classes` — `[]`

### AppleEmbeddedUSBXHCIFL1100Init

- `IOClass` — `"AppleEmbeddedUSBXHCIFL1100Init"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IONameMatch` — `"usb-xhci-init,FL1100"`
- `observed_classes` — `[]`

## Windows boundary

UEFI xHCI and storage discovery first. Windows inbox xHCI, hub, storage and HID require a compatible runtime handoff.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
