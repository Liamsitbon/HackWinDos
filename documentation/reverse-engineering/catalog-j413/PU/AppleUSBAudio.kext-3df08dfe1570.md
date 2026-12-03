# AppleUSBAudio.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleUSBAudio.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleUSBAudio`.
- Version: `910.2`.
- Declared executable: `AppleUSBAudio`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleAudioClockLibs`.
- Declared kernel dependency `com.apple.driver.AppleUSBHostMergeProperties`.
- Declared kernel dependency `com.apple.driver.usb.AppleUSBHostCompositeDevice`.
- Declared kernel dependency `com.apple.iokit.IOAudioFamily`.
- Declared kernel dependency `com.apple.iokit.IOPCIFamily`.
- Declared kernel dependency `com.apple.iokit.IOUSBHostFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.

### Adapter HID

- `IOClass` — `"AppleUSBHostMergeProperties"`
- `IOProviderClass` — `"IOHIDDevice"`
- `observed_classes` — `[]`

### Apple LED Display Audio

- `IOClass` — `"AppleUSBHostMergeProperties"`
- `IOProviderClass` — `"IOUSBHostDevice"`
- `observed_classes` — `[]`

### Apple LED Display Audio #2

- `IOClass` — `"AppleUSBHostMergeProperties"`
- `IOProviderClass` — `"IOUSBHostDevice"`
- `observed_classes` — `[]`

### Apple Studio Display

- `IOClass` — `"AppleUSBHostMergeProperties"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### AppleUSBAudioComposite

- `IOClass` — `"AppleUSBAudioComposite"`
- `IOProviderClass` — `"IOUSBHostDevice"`
- `observed_classes` — `[]`

### AppleUSBAudioControl

- `IOClass` — `"AppleUSBAudioDevice"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### AppleUSBAudioControlNub

- `IOClass` — `"AppleUSBAudioControlNub"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### AppleUSBAudioStream

- `IOClass` — `"AppleUSBAudioStreamNode"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### AppleUSBTrinityAudioControl

- `IOClass` — `"AppleUSBTrinityAudioDevice"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### InterfaceAssociationClass

- `IOClass` — `"AppleUSBAudioComposite"`
- `IOProviderClass` — `"IOUSBHostDevice"`
- `observed_classes` — `[]`

### InterfaceDriver

- `IOClass` — `"IOService"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### LG LED Display Audio

- `IOClass` — `"AppleUSBHostMergeProperties"`
- `IOProviderClass` — `"IOUSBHostDevice"`
- `observed_classes` — `[]`

### USB-C Earpods

- `IOClass` — `"AppleUSBHostMergeProperties"`
- `IOProviderClass` — `"IOUSBHostDevice"`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
