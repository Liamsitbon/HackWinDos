# AppleEmbeddedUSBHost.kext

Priority **P0** · Windows boot and platform contracts.

Family **boot-usb**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleEmbeddedUSBHost.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleEmbeddedUSBHost`.
- Version: `1`.
- Declared executable: `AppleEmbeddedUSBHost`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.driver.AppleMobileFileIntegrity`.
- Declared kernel dependency `com.apple.driver.AppleUSBHostMergeProperties`.
- Declared kernel dependency `com.apple.driver.usb.AppleUSBCommon`.
- Declared kernel dependency `com.apple.driver.usb.AppleUSBHostCompositeDevice`.
- Declared kernel dependency `com.apple.driver.usb.AppleUSBHub`.
- Declared kernel dependency `com.apple.iokit.IOUSBHostFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### AppleEmbeddedUSBCardReader

- `IOClass` — `"AppleUSBHostMergeProperties"`
- `IOProviderClass` — `"IOUSBHostDevice"`
- `observed_classes` — `[]`

### AppleEmbeddedUSBCardReaderPrototype

- `IOClass` — `"AppleUSBHostMergeProperties"`
- `IOProviderClass` — `"IOUSBHostDevice"`
- `observed_classes` — `[]`

### AppleEmbeddedUSBDeviceSupport

- `IOClass` — `"AppleEmbeddedUSBDeviceSupport"`
- `IOProviderClass` — `"AppleEmbeddedUSBDevice"`
- `observed_classes` — `[]`

### AppleTICD2E22

- `IOClass` — `"AppleTICD2E22"`
- `IOProviderClass` — `"AppleARMIICDevice"`
- `IONameMatch` — `"usb-repeater-i2c,ticd2e22"`
- `observed_classes` — `[]`

### AppleUSB20AccessoryHub0

- `IOClass` — `"AppleUSB20AccessoryHub"`
- `IOProviderClass` — `"AppleEmbeddedUSBDevice"`
- `observed_classes` — `[]`

### AppleUSB20AccessoryHub1

- `IOClass` — `"AppleUSB20AccessoryHub"`
- `IOProviderClass` — `"AppleEmbeddedUSBDevice"`
- `observed_classes` — `[]`

### AppleUSB20Hub_32789

- `IOClass` — `"AppleUSB20Hub_32789"`
- `IOProviderClass` — `"IOUSBHostDevice"`
- `observed_classes` — `[]`

### AppleUSB20Hub_32789_merge

- `IOClass` — `"AppleUSBHostMergeProperties"`
- `IOProviderClass` — `"IOUSBHostDevice"`
- `observed_classes` — `[]`

### AppleUSB30AccessoryHub0

- `IOClass` — `"AppleUSB30AccessoryHub"`
- `IOProviderClass` — `"AppleEmbeddedUSBDevice"`
- `observed_classes` — `[]`

### AppleUSB30AccessoryHub1

- `IOClass` — `"AppleUSB30AccessoryHub"`
- `IOProviderClass` — `"AppleEmbeddedUSBDevice"`
- `observed_classes` — `[]`

### AppleUSBHubIICDevice

- `IOClass` — `"AppleUSBHubIICDevice"`
- `IOProviderClass` — `"AppleARMIICDevice"`
- `IONameMatch` — `"usb-hub-i2c"`
- `observed_classes` — `[]`

### ParrotUSBResetLockup

- `IOClass` — `"AppleUSBHostMergeProperties"`
- `IOProviderClass` — `"AppleT8101USB20XHCILightningPort"`
- `observed_classes` — `[]`

### iOSDFU-Merge

- `IOClass` — `"AppleUSBHostMergeProperties"`
- `IOProviderClass` — `"AppleEmbeddedUSBDevice"`
- `observed_classes` — `[]`

### iOSRecovery-Merge

- `IOClass` — `"AppleUSBHostMergeProperties"`
- `IOProviderClass` — `"AppleEmbeddedUSBDevice"`
- `observed_classes` — `[]`

## Windows boundary

UEFI xHCI and storage discovery first. Windows inbox xHCI, hub, storage and HID require a compatible runtime handoff.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
