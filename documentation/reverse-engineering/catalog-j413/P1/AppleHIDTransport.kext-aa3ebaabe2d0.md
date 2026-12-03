# AppleHIDTransport.kext

Priority **P1** · Built-in input, graphics and coprocessor transport.

Family **input**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleHIDTransport.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleHIDTransport`.
- Version: `1020.1`.
- Declared executable: `AppleHIDTransport`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.driver.AppleInputDeviceSupport`.
- Declared kernel dependency `com.apple.driver.AppleSMC`.
- Declared kernel dependency `com.apple.driver.AppleSPU`.
- Declared kernel dependency `com.apple.iokit.IOHIDFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.

### AppleHIDTransportDeviceDummy

- `IOClass` — `"AppleHIDTransportDeviceDummy"`
- `IOProviderClass` — `"IOPlatformDevice"`
- `IONameMatch` — `["hid-transport,dummy"]`
- `observed_classes` — `[]`

### AppleHIDTransportHIDDevice

- `IOClass` — `"AppleHIDTransportHIDDevice"`
- `IOProviderClass` — `"AppleHIDTransportInterface"`
- `IOPropertyMatchKeys` — `["InterfaceType"]`
- `observed_classes` — `["AppleHIDTransportHIDDevice"]`

## Windows boundary

Confirm the DockChannel/MTP resources and startup sequence, parse real HID descriptors, then publish verified keyboard and touchpad reports through VHF.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
