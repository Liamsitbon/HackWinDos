# AppleGameControllerPersonality.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleGameControllerPersonality.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleGameControllerPersonality`.
- Version: `14.2.3`.
- Declared executable: `AppleGameControllerPersonality`.
- Loaded kernel ID: no.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.iokit.IOHIDFamily`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.private`.

### Access Controller IOService

- `IOClass` — `"AppleGCHIDUserEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### AppleGCHIDUserEventDriver Device Property Merge

- `IOClass` — `"AppleGCHIDProviderPropertyMerger"`
- `IOProviderClass` — `"AppleGCHIDUserEventDriver"`
- `observed_classes` — `[]`

### DualSense Controller IOService

- `IOClass` — `"AppleGCHIDUserEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### DualSense Edge Controller IOService

- `IOClass` — `"AppleGCHIDUserEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### Extended MFi Controller Driver Service

- `IOClass` — `"AppleGCIOHIDEventDriverPropertyMerger"`
- `IOProviderClass` — `"IOHIDEventDriver"`
- `IOPropertyMatchKeys` — `["GameControllerType"]`
- `observed_classes` — `[]`

### Extended MFi Controller IOHIDEventDriver Device Property Merge

- `IOClass` — `"AppleGCIOHIDEventDriverPropertyMerger"`
- `IOProviderClass` — `"IOHIDEventDriver"`
- `IOPropertyMatchKeys` — `["GameControllerType"]`
- `observed_classes` — `[]`

### GC User Driver Service

- `IOClass` — `"IOHIDProviderPropertyMerger"`
- `IOProviderClass` — `"AppleGCHIDUserEventDriver"`
- `observed_classes` — `[]`

### Generic Controller Device

- `IOClass` — `"AppleGCHIDUserEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### Luna Controller IOService

- `IOClass` — `"AppleGCHIDUserEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### Nintendo JoyCon Grip IOService

- `IOClass` — `"AppleGCHIDUserEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### Nintendo JoyCon L IOService

- `IOClass` — `"AppleGCHIDUserEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### Nintendo JoyCon R IOService

- `IOClass` — `"AppleGCHIDUserEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### Nintendo Switch N64 Controller IOService

- `IOClass` — `"AppleGCHIDUserEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### Nintendo Switch Pro Controller IOService

- `IOClass` — `"AppleGCHIDUserEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### Nintendo Switch SNES Controller IOService

- `IOClass` — `"AppleGCHIDUserEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### Playstation Dualshock Controller IOService

- `IOClass` — `"AppleGCHIDUserEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### Standard MFi Controller Driver Service

- `IOClass` — `"AppleGCIOHIDEventDriverPropertyMerger"`
- `IOProviderClass` — `"IOHIDEventDriver"`
- `IOPropertyMatchKeys` — `["GameControllerType"]`
- `observed_classes` — `[]`

### Standard MFi Controller IOHIDEventDriver Device Property Merge

- `IOClass` — `"AppleGCIOHIDEventDriverPropertyMerger"`
- `IOProviderClass` — `"IOHIDEventDriver"`
- `IOPropertyMatchKeys` — `["GameControllerType"]`
- `observed_classes` — `[]`

### Steam Controller 2 Nereid Dongle IOService

- `IOClass` — `"SteamControllerUserEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### Steam Controller 2 Proteus Dongle IOService

- `IOClass` — `"SteamControllerUserEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### Steam Controller 2 Wired IOService

- `IOClass` — `"AppleGCHIDUserEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### T1 DualShock 4 Controller IOService

- `IOClass` — `"AppleGCHIDUserEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### Xbox 360 Controller IOService

- `IOClass` — `"AppleGCHIDUserEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### Xbox Adaptive Controller

- `IOClass` — `"AppleGCHIDUserEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### Xbox Elite V2 Controller

- `IOClass` — `"AppleGCHIDUserEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### Xbox Elite V2 USB IOService

- `IOClass` — `"AppleGCHIDUserEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### Xbox Series X Wired Controller IOService

- `IOClass` — `"AppleGCHIDUserEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### Xbox Series X Wireless Controller

- `IOClass` — `"AppleGCHIDUserEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### Xbox Wired Controller IOService

- `IOClass` — `"AppleGCHIDUserEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

### Xbox Wireless Controller

- `IOClass` — `"AppleGCHIDUserEventDriver"`
- `IOProviderClass` — `"IOHIDInterface"`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
