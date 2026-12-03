# IOAccessoryManager.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/IOAccessoryManager.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.iokit.IOAccessoryManager`.
- Version: `1.0.0`.
- Declared executable: `IOAccessoryManager`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.driver.AppleOnboardSerial`.
- Declared kernel dependency `com.apple.iokit.IOHIDFamily`.
- Declared kernel dependency `com.apple.iokit.IOSerialFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### Bulk Data

- `IOClass` — `"IOAccessoryIDBusBulkData"`
- `IOProviderClass` — `"IOAccessoryManagerAID"`
- `observed_classes` — `[]`

### Bulk Data EA

- `IOClass` — `"IOAccessoryIDBusEA"`
- `IOProviderClass` — `"IOAccessoryBulkDataEndpoint"`
- `observed_classes` — `[]`

### Bulk Data HID

- `IOClass` — `"IOAccessoryIDBusHIDDevice"`
- `IOProviderClass` — `"IOAccessoryBulkDataEndpoint"`
- `observed_classes` — `[]`

### Bulk Data HID Input

- `IOClass` — `"IOAccessoryIDBusHIDDevice"`
- `IOProviderClass` — `"IOAccessoryBulkDataEndpoint"`
- `observed_classes` — `[]`

### Bulk Data PD

- `IOClass` — `"IOAccessoryIDBusPD"`
- `IOProviderClass` — `"IOAccessoryBulkDataEndpoint"`
- `observed_classes` — `[]`

### Bulk Data Proxy PD

- `IOClass` — `"IOAccessoryIDBusProxyPD"`
- `IOProviderClass` — `"IOAccessoryBulkDataEndpoint"`
- `observed_classes` — `[]`

### Bulk Data SNTP

- `IOClass` — `"IOAccessoryPortIDBusSNTP"`
- `IOProviderClass` — `"IOAccessoryBulkDataEndpoint"`
- `observed_classes` — `[]`

### Bulk Data System States

- `IOClass` — `"IOAccessoryIDBusSystemStates"`
- `IOProviderClass` — `"IOAccessoryBulkDataEndpoint"`
- `observed_classes` — `[]`

### Dock 0-pin

- `IOClass` — `"IOAccessoryDock0PinBuiltin"`
- `IOProviderClass` — `"IOService"`
- `IONameMatch` — `["dock,0pin"]`
- `observed_classes` — `[]`

### Dock 30-pin

- `IOClass` — `"IOAccessoryDock30PinBuiltIn"`
- `IOProviderClass` — `"IOService"`
- `IONameMatch` — `["dock,30pin"]`
- `observed_classes` — `[]`

### Dock USB UFP

- `IOClass` — `"IOAccessoryDockUSB_UFP"`
- `IOProviderClass` — `"IOService"`
- `IONameMatch` — `["dock,usb-ufp"]`
- `observed_classes` — `[]`

### HSAID Bulk Data

- `IOClass` — `"IOAccessoryHSAIDBulkData"`
- `IOProviderClass` — `"IOAccessoryManagerHSAID"`
- `observed_classes` — `[]`

### IAP ID Bus

- `IOClass` — `"IOAccessoryPortIDBus"`
- `IOProviderClass` — `"IOAccessoryBulkDataEndpoint"`
- `observed_classes` — `[]`

### IAP Serial Port

- `IOClass` — `"IOAccessoryPortSerialSync"`
- `IOProviderClass` — `"AppleOnboardSerialSync"`
- `IONameMatch` — `"iap,uart"`
- `observed_classes` — `[]`

### IOPort Auto Match

- `IOClass` — `"IOPort"`
- `IOProviderClass` — `"IOPlatformDevice"`
- `IONameMatch` — `["port"]`
- `observed_classes` — `[]`

### KeyboardA Property Merge

- `IOClass` — `"IOHIDProviderPropertyMerger"`
- `IOProviderClass` — `"IOHIDDevice"`
- `IOPropertyMatchKeys` — `["ProductID", "VendorID"]`
- `observed_classes` — `[]`

### KeyboardB Property Merge

- `IOClass` — `"IOHIDProviderPropertyMerger"`
- `IOProviderClass` — `"IOHIDDevice"`
- `IOPropertyMatchKeys` — `["ProductID", "VendorID"]`
- `observed_classes` — `[]`

### Power Source Detect

- `IOClass` — `"IOAccessoryUSBPowerSourceDetect"`
- `IOProviderClass` — `"IOAccessoryManager"`
- `observed_classes` — `[]`

### VADResourceArbiter

- `IOClass` — `"VADResourceArbiter"`
- `IOProviderClass` — `"IOAccessoryManager"`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
