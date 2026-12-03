# XboxGamepad.dext

Priority **P3** · Additional hardware to investigate.

Family **media-accessories**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/DriverExtensions/XboxGamepad.dext`.
- Component kind: `dext`.
- Bundle identifier: `com.apple.gamecontroller.driver.XboxGamepad`.
- Version: `14.2.3`.
- Declared executable: `XboxGamepad`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Info.plist`.

## Dependencies and matching

No kernel dependency listed in the collected metadata.

### Xbox360Device

- `IOClass` — `"IOUserService"`
- `IOProviderClass` — `"IOUSBHostDevice"`
- `IOUserClass` — `"XboxUSBDevice"`
- `observed_classes` — `["IOUserService"]`

### Xbox360Gamepad

- `IOClass` — `"AppleUserHIDDevice"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `IOUserClass` — `"Xbox360Gamepad"`
- `observed_classes` — `[]`

### XboxEliteV2Device

- `IOClass` — `"IOUserService"`
- `IOProviderClass` — `"IOUSBHostDevice"`
- `IOUserClass` — `"XboxUSBDevice"`
- `observed_classes` — `["IOUserService"]`

### XboxEliteV2Gamepad

- `IOClass` — `"AppleUserHIDDevice"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `IOUserClass` — `"XboxEliteV2Gamepad"`
- `observed_classes` — `[]`

### XboxOneSDevice

- `IOClass` — `"IOUserService"`
- `IOProviderClass` — `"IOUSBHostDevice"`
- `IOUserClass` — `"XboxUSBDevice"`
- `observed_classes` — `["IOUserService"]`

### XboxOneSGamepad

- `IOClass` — `"AppleUserHIDDevice"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `IOUserClass` — `"XboxOneSGamepad"`
- `observed_classes` — `[]`

### XboxSeriesXDevice

- `IOClass` — `"IOUserService"`
- `IOProviderClass` — `"IOUSBHostDevice"`
- `IOUserClass` — `"XboxUSBDevice"`
- `observed_classes` — `["IOUserService"]`

### XboxSeriesXGamepad

- `IOClass` — `"AppleUserHIDDevice"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `IOUserClass` — `"XboxSeriesXGamepad"`
- `observed_classes` — `[]`

## Windows boundary

Identify the service/provider and hardware transport before selecting an inbox driver or device-specific runtime model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
