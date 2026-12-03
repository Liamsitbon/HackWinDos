# AppleUSBHostT8310.kext

Priority **P4** · Apple runtime, app components and alternatives without J413 evidence.

Family **unqualified-variant**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleUSBHostT8310.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.usb.AppleUSBHostT8310`.
- Version: `1`.
- Declared executable: `AppleUSBHostT8310`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleTypeCPhy`.
- Declared kernel dependency `com.apple.driver.usb.AppleUSBEHCI`.
- Declared kernel dependency `com.apple.driver.usb.AppleUSBOHCI`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### AppleT8310USBEHCI

- `IOClass` — `"AppleARMUSBEHCI"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"usb-ehci,t8310"`
- `observed_classes` — `[]`

### AppleT8310USBOHCI

- `IOClass` — `"AppleARMUSBOHCI"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"usb-ohci,t8310"`
- `observed_classes` — `[]`

## Windows boundary

Confirm board, chip and provider before assigning this inactive variant to the J413 hardware path.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
