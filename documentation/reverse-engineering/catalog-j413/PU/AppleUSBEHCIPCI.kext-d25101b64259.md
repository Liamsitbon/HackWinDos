# AppleUSBEHCIPCI.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/IOUSBHostFamily.kext/Contents/PlugIns/AppleUSBEHCIPCI.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.usb.AppleUSBEHCIPCI`.
- Version: `1.2`.
- Declared executable: `AppleUSBEHCIPCI`.
- Loaded kernel ID: no.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.usb.AppleUSBCommon`.
- Declared kernel dependency `com.apple.driver.usb.AppleUSBEHCI`.
- Declared kernel dependency `com.apple.iokit.IOPCIFamily`.
- Declared kernel dependency `com.apple.iokit.IOUSBHostFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### AppleUSBEHCIPCI

- `IOClass` — `"AppleUSBEHCIPCI"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IOPCIClassMatch` — `"0x0c032000"`
- `observed_classes` — `[]`

### AppleUSBEHCIPI7C9X440SL

- `IOClass` — `"AppleUSBEHCIPI7C9X440SL"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IOPCIPrimaryMatch` — `"0x400f12d8"`
- `observed_classes` — `[]`

### ThunderboltDisplay2011

- `IOClass` — `"AppleUSBHostMergeProperties"`
- `IOProviderClass` — `"AppleUSBEHCIPCI"`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
