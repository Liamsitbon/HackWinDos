# com.apple.DriverKit-IOUserDockChannelSerial.dext

Priority **P1** · Built-in input, graphics and coprocessor transport.

Family **input**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/DriverExtensions/com.apple.DriverKit-IOUserDockChannelSerial.dext`.
- Component kind: `dext`.
- Bundle identifier: `com.apple.DriverKit-IOUserDockChannelSerial`.
- Version: `1`.
- Declared executable: `com.apple.DriverKit-IOUserDockChannelSerial`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Info.plist`.

## Dependencies and matching

No kernel dependency listed in the collected metadata.

### IOUserDockChannelSerial

- `IOClass` — `"IOUserService"`
- `IOProviderClass` — `"IOUserResources"`
- `IOUserClass` — `"IOUserDockChannelSerial"`
- `observed_classes` — `["IOUserService"]`

## Windows boundary

Confirm the DockChannel/MTP resources and startup sequence, parse real HID descriptors, then publish verified keyboard and touchpad reports through VHF.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
