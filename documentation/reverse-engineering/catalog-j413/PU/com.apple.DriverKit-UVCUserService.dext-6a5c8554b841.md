# com.apple.DriverKit-UVCUserService.dext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/DriverExtensions/com.apple.DriverKit-UVCUserService.dext`.
- Component kind: `dext`.
- Bundle identifier: `com.apple.DriverKit-UVCUserService`.
- Version: `1`.
- Declared executable: `com.apple.DriverKit-UVCUserService`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Info.plist`.

## Dependencies and matching

No kernel dependency listed in the collected metadata.

### UVCMatching-Display

- `IOClass` — `"UVCService"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `IOUserClass` — `"UVCUserService"`
- `observed_classes` — `[]`

### UVCMatching-Display-1

- `IOClass` — `"UVCService"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `IOUserClass` — `"UVCUserService"`
- `observed_classes` — `[]`

### UVCMatching-Display-2

- `IOClass` — `"UVCService"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `IOUserClass` — `"UVCUserService"`
- `observed_classes` — `[]`

### UVCMatching-ExternalCamera

- `IOClass` — `"UVCService"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `IOUserClass` — `"UVCUserService"`
- `observed_classes` — `[]`

### UVCMatching-ExternalCameraElgato

- `IOClass` — `"UVCService"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `IOUserClass` — `"UVCUserService"`
- `observed_classes` — `[]`

### UVCMatching-ExternalCameraLG

- `IOClass` — `"UVCService"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `IOUserClass` — `"UVCUserService"`
- `observed_classes` — `[]`

### UVCMatching-ExternalCameraLogitech

- `IOClass` — `"UVCService"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `IOUserClass` — `"UVCUserService"`
- `observed_classes` — `[]`

### UVCMatching-ExternalCameraRazer

- `IOClass` — `"UVCService"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `IOUserClass` — `"UVCUserService"`
- `observed_classes` — `[]`

### UVCMatching-ExternalRollCamera

- `IOClass` — `"UVCService"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `IOUserClass` — `"UVCUserService"`
- `observed_classes` — `[]`

### UVCMatching-iBridge

- `IOClass` — `"UVCService"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `IOUserClass` — `"UVCUserService"`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
