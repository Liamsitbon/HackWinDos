# AppleH13CameraInterface.kext

Priority **P3** · Additional hardware to investigate.

Family **media-accessories**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleH13CameraInterface.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleH13CameraInterface`.
- Version: `11.6.0`.
- Declared executable: `AppleH13CameraInterface`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.iokit.IOReportFamily`.
- Declared kernel dependency `com.apple.iokit.IOSurface`.
- Declared kernel dependency `com.apple.kec.corecrypto`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### generic

- `IOClass` — `"AppleH13CamIn"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"isp,h13-generic"`
- `observed_classes` — `["AppleH13CamIn"]`

### t8015

- `IOClass` — `"AppleH13CamIn"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"isp,t8015"`
- `observed_classes` — `["AppleH13CamIn"]`

### t8020

- `IOClass` — `"AppleH13CamIn"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"isp,t8020"`
- `observed_classes` — `["AppleH13CamIn"]`

### t8030

- `IOClass` — `"AppleH13CamIn"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"isp,t8030"`
- `observed_classes` — `["AppleH13CamIn"]`

### t8101

- `IOClass` — `"AppleH13CamIn"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"isp,t8101"`
- `observed_classes` — `["AppleH13CamIn"]`

### t8103

- `IOClass` — `"AppleH13CamIn"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"isp,t8103"`
- `observed_classes` — `["AppleH13CamIn"]`

## Windows boundary

Identify the service/provider and hardware transport before selecting an inbox driver or device-specific runtime model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
