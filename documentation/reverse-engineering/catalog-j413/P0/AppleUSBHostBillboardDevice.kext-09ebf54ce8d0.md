# AppleUSBHostBillboardDevice.kext

Priority **P0** · Windows boot and platform contracts.

Family **boot-usb**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/IOUSBHostFamily.kext/Contents/PlugIns/AppleUSBHostBillboardDevice.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.usb.AppleUSBHostBillboardDevice`.
- Version: `1.0`.
- Declared executable: `AppleUSBHostBillboardDevice`.
- Loaded kernel ID: no.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.usb.AppleUSBCommon`.
- Declared kernel dependency `com.apple.iokit.IOUSBHostFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.

### Billboard Device

- `IOClass` — `"AppleUSBHostCompositeDevice"`
- `IOProviderClass` — `"IOUSBHostDevice"`
- `observed_classes` — `[]`

### Billboard Device Properties

- `IOClass` — `"AppleUSBHostMergeProperties"`
- `IOProviderClass` — `"IOUSBHostDevice"`
- `observed_classes` — `[]`

### Billboard Interface

- `IOClass` — `"AppleUSBHostBillboardDevice"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### Billboard Interface Properties

- `IOClass` — `"AppleUSBHostMergeProperties"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

## Windows boundary

UEFI xHCI and storage discovery first. Windows inbox xHCI, hub, storage and HID require a compatible runtime handoff.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
