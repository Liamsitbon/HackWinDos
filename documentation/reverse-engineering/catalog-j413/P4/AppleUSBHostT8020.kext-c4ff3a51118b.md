# AppleUSBHostT8020.kext

Priority **P4** · Apple runtime, app components and alternatives without J413 evidence.

Family **unqualified-variant**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleUSBHostT8020.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.usb.AppleUSBHostT8020`.
- Version: `1`.
- Declared executable: `AppleUSBHostT8020`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.driver.AppleEmbeddedUSB`.
- Declared kernel dependency `com.apple.driver.AppleEmbeddedUSBHost`.
- Declared kernel dependency `com.apple.driver.AppleUSBHSIC`.
- Declared kernel dependency `com.apple.driver.usb.AppleUSBCommon`.
- Declared kernel dependency `com.apple.driver.usb.AppleUSBEHCI`.
- Declared kernel dependency `com.apple.driver.usb.AppleUSBOHCI`.
- Declared kernel dependency `com.apple.iokit.IOUSBHostFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### AppleT8002USBOHCI

- `IOClass` — `"AppleT8002USBOHCI"`
- `IOProviderClass` — `"AppleEmbeddedUSBNub"`
- `IONameMatch` — `"usb-ohci,t8002"`
- `observed_classes` — `[]`

### AppleT8020USBEHCI

- `IOClass` — `"AppleT8020USBEHCI"`
- `IOProviderClass` — `"AppleEmbeddedUSBNub"`
- `IONameMatch` — `"usb-ehci,t8020"`
- `observed_classes` — `[]`

## Windows boundary

Confirm board, chip and provider before assigning this inactive variant to the J413 hardware path.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
