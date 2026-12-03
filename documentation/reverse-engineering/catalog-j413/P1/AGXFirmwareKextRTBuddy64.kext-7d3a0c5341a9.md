# AGXFirmwareKextRTBuddy64.kext

Priority **P1** · Built-in input, graphics and coprocessor transport.

Family **firmware-transport**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AGXFirmwareKextRTBuddy64.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.AGXFirmwareKextRTBuddy64`.
- Version: `363.5.5`.
- Declared executable: `AGXFirmwareKextRTBuddy64`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.RTBuddy`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.

## Windows boundary

Identify the coprocessor endpoint and firmware version, mailbox lifecycle, address translation and bounded recovery before enabling any client.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
