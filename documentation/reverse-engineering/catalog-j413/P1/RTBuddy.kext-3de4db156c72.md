# RTBuddy.kext

Priority **P1** · Built-in input, graphics and coprocessor transport.

Family **firmware-transport**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/RTBuddy.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.RTBuddy`.
- Version: `1.0.0`.
- Declared executable: `RTBuddy`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleA7IOP`.
- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.driver.IOSlaveProcessor`.
- Declared kernel dependency `com.apple.iokit.CoreAnalyticsFamily`.
- Declared kernel dependency `com.apple.iokit.IOReportFamily`.
- Declared kernel dependency `com.apple.kec.corecrypto`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### RTBuddy

- `IOClass` — `"RTBuddy"`
- `IOProviderClass` — `"AppleA7IOPNub"`
- `IONameMatch` — `"iop-nub,rtbuddy-v2"`
- `observed_classes` — `["RTBuddy"]`

### RTBuddy64

- `IOClass` — `"RTBuddy64"`
- `IOProviderClass` — `"AppleA7IOPNub"`
- `IONameMatch` — `"iop-nub,rtbuddy"`
- `observed_classes` — `[]`

### RTBuddyARG

- `IOClass` — `"RTBuddyARG"`
- `IOProviderClass` — `"AppleA7IOPNub"`
- `IONameMatch` — `"iop-nub,rtbuddy-arg"`
- `observed_classes` — `[]`

### RTBuddyRouteOnly

- `IOClass` — `"RTBuddyRouteOnly"`
- `IOProviderClass` — `"AppleA7IOPNub"`
- `IONameMatch` — `"iop-nub,rtbuddy-route-only"`
- `observed_classes` — `[]`

### RTBuddyService

- `IOClass` — `"RTBuddyService"`
- `IOProviderClass` — `"RTBuddy"`
- `observed_classes` — `["RTBuddyService"]`

## Windows boundary

Identify the coprocessor endpoint and firmware version, mailbox lifecycle, address translation and bounded recovery before enabling any client.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
