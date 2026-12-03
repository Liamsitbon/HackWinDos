# ApplePMGR.kext

Priority **P0** · Windows boot and platform contracts.

Family **platform**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/ApplePMGR.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.ApplePMGR`.
- Version: `1`.
- Declared executable: `ApplePMGR`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.iokit.IOReportFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### AppleBringUpPMGR

- `IOClass` — `"AppleBringUpPMGR"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"pmgr1,bring-up"`
- `observed_classes` — `[]`

### ApplePMGRv2

- `IOClass` — `"ApplePMGRv2"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"pmgr2,arch"`
- `observed_classes` — `[]`

## Windows boundary

Verify the J413 ADT, m1n1 handoff and Mu ACPI resources. Establish DMA, IRQ and power ownership at the platform layer.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
