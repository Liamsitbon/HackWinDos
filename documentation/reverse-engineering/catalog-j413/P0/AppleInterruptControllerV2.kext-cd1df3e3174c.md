# AppleInterruptControllerV2.kext

Priority **P0** · Windows boot and platform contracts.

Family **platform**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleInterruptControllerV2.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleInterruptControllerV2`.
- Version: `1.0.0d1`.
- Declared executable: `AppleInterruptControllerV2`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### AppleInterruptControllerV2

- `IOClass` — `"AppleInterruptControllerV2"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"aic,2"`
- `observed_classes` — `["AppleInterruptControllerV2"]`

## Windows boundary

Verify the J413 ADT, m1n1 handoff and Mu ACPI resources. Establish DMA, IRQ and power ownership at the platform layer.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
