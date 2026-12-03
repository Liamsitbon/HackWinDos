# AppleVirtIO.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleVirtIO.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleVirtIO`.
- Version: `263.60.2`.
- Declared executable: `AppleVirtIO`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.iokit.IOHIDFamily`.
- Declared kernel dependency `com.apple.iokit.IONetworkingFamily`.
- Declared kernel dependency `com.apple.iokit.IOPCIFamily`.
- Declared kernel dependency `com.apple.iokit.IOSerialFamily`.
- Declared kernel dependency `com.apple.iokit.IOStorageFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.

### AppleVirtIO9P

- `IOClass` — `"AppleVirtIO9P"`
- `IOProviderClass` — `"AppleVirtIOTransport"`
- `observed_classes` — `[]`

### AppleVirtIOBalloon

- `IOClass` — `"AppleVirtIOBalloon"`
- `IOProviderClass` — `"AppleVirtIOTransport"`
- `observed_classes` — `[]`

### AppleVirtIOBlock

- `IOClass` — `"AppleVirtIOBlockStorageDevice"`
- `IOProviderClass` — `"AppleVirtIOTransport"`
- `observed_classes` — `[]`

### AppleVirtIOConsole

- `IOClass` — `"AppleVirtIOConsole"`
- `IOProviderClass` — `"AppleVirtIOTransport"`
- `observed_classes` — `[]`

### AppleVirtIOEntropy

- `IOClass` — `"AppleVirtIOEntropy"`
- `IOProviderClass` — `"AppleVirtIOTransport"`
- `observed_classes` — `[]`

### AppleVirtIOFS

- `IOClass` — `"AppleVirtIOFS"`
- `IOProviderClass` — `"AppleVirtIOTransport"`
- `observed_classes` — `[]`

### AppleVirtIOIOMMU

- `IOClass` — `"AppleVirtIOIOMMU"`
- `IOProviderClass` — `"AppleVirtIOTransport"`
- `observed_classes` — `[]`

### AppleVirtIOInput

- `IOClass` — `"AppleVirtIOInput"`
- `IOProviderClass` — `"AppleVirtIOTransport"`
- `observed_classes` — `[]`

### AppleVirtIOInputKeyboard

- `IOClass` — `"AppleVirtIOInputKeyboard"`
- `IOProviderClass` — `"AppleVirtIOInput"`
- `IOPropertyMatchKeys` — `["AppleVirtIOInputType"]`
- `observed_classes` — `[]`

### AppleVirtIOInputMouse

- `IOClass` — `"AppleVirtIOInputMouse"`
- `IOProviderClass` — `"AppleVirtIOInput"`
- `IOPropertyMatchKeys` — `["AppleVirtIOInputType"]`
- `observed_classes` — `[]`

### AppleVirtIOInputTrackpad

- `IOClass` — `"AppleVirtIOInputTrackpad"`
- `IOProviderClass` — `"AppleVirtIOInput"`
- `IOPropertyMatchKeys` — `["AppleVirtIOInputType"]`
- `observed_classes` — `[]`

### AppleVirtIONetwork

- `IOClass` — `"AppleVirtIONetwork"`
- `IOProviderClass` — `"AppleVirtIOTransport"`
- `observed_classes` — `[]`

### AppleVirtIOPCITransport

- `IOClass` — `"AppleVirtIOPCITransport"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IOPCIPrimaryMatch` — `"0x00001af4&0x0000FFFF"`
- `observed_classes` — `[]`

### AppleVirtIOSocket

- `IOClass` — `"AppleVirtIOSocket"`
- `IOProviderClass` — `"AppleVirtIOTransport"`
- `observed_classes` — `[]`

### AppleVirtIOSocketPrivate

- `IOClass` — `"AppleVirtIOSocket"`
- `IOProviderClass` — `"AppleVirtIOTransport"`
- `observed_classes` — `[]`

### AppleVirtIOSocketPrivateTransport

- `IOClass` — `"AppleVirtIOPCITransport"`
- `IOProviderClass` — `"IOPCIDevice"`
- `IOPCIPrimaryMatch` — `"0x1a0d106b"`
- `observed_classes` — `[]`

### AppleVirtIOSound

- `IOClass` — `"AppleVirtIOSound"`
- `IOProviderClass` — `"AppleVirtIOTransport"`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
