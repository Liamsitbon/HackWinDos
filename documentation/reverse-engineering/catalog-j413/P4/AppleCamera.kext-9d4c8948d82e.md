# AppleCamera.kext

Priority **P4** · Apple runtime, app components and alternatives without J413 evidence.

Family **unqualified-variant**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleCamera.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleCamera`.
- Version: `20.203.1`.
- Declared executable: `AppleCamera`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.driver.AppleAuthCP`.
- Declared kernel dependency `com.apple.driver.IODARTFamily`.
- Declared kernel dependency `com.apple.driver.RTBuddy`.
- Declared kernel dependency `com.apple.iokit.IOReportFamily`.
- Declared kernel dependency `com.apple.iokit.IOSurface`.
- Declared kernel dependency `com.apple.kec.corecrypto`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### RTBuddyBringup

- `IOClass` — `"AppleCamera"`
- `IOProviderClass` — `"RTBuddyService"`
- `IOPropertyMatchKeys` — `["role"]`
- `observed_classes` — `[]`

### generic

- `IOClass` — `"AppleCamera"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"isp,isp-generic-1"`
- `observed_classes` — `[]`

### generic-ex

- `IOClass` — `"AppleCamera"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"isp,isp-generic-ex"`
- `observed_classes` — `[]`

### isp-exclave

- `IOClass` — `"AppleExclaveCameraProxy"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"isp,isp-exclave-proxy"`
- `observed_classes` — `[]`

## Windows boundary

Confirm board, chip and provider before assigning this inactive variant to the J413 hardware path.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
