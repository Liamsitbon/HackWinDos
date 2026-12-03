# AppleH16ANEInterface.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleH16ANEInterface.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleH16ANEInterface`.
- Version: `10.205.2`.
- Declared executable: `AppleH16ANEInterface`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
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

### ANEDriver

- `IOClass` — `"H1xANELoadBalancer"`
- `IOProviderClass` — `"IOResources"`
- `observed_classes` — `["H1xANELoadBalancer"]`

### ANEExclaveProxy

- `IOClass` — `"ANEExclaveProxy"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["ane,ane1-exclave-proxy", "ane,ane-exclave-proxy"]`
- `observed_classes` — `[]`

### RTBuddyBringup

- `IOClass` — `"H11ANEIn"`
- `IOProviderClass` — `"RTBuddyService"`
- `IOPropertyMatchKeys` — `["role"]`
- `observed_classes` — `["H11ANEIn"]`

### RTBuddyBringup1

- `IOClass` — `"H11ANEIn"`
- `IOProviderClass` — `"RTBuddyService"`
- `IOPropertyMatchKeys` — `["role"]`
- `observed_classes` — `["H11ANEIn"]`

### t8020

- `IOClass` — `"H11ANEIn"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"ane,t8020"`
- `observed_classes` — `["H11ANEIn"]`

### t8132exclave

- `IOClass` — `"H11ANEIn"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"ane,t8132exclave"`
- `observed_classes` — `["H11ANEIn"]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
