# ACPI_SMC_PlatformPlugin.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/IOPlatformPluginFamily.kext/Contents/PlugIns/ACPI_SMC_PlatformPlugin.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.ACPI_SMC_PlatformPlugin`.
- Version: `1.0.0`.
- Declared executable: `ACPI_SMC_PlatformPlugin`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleSMC`.
- Declared kernel dependency `com.apple.driver.IOPlatformPluginFamily`.
- Declared kernel dependency `com.apple.driver.IOPlatformPluginLegacy`.
- Declared kernel dependency `com.apple.iokit.IOACPIFamily`.
- Declared kernel dependency `com.apple.iokit.IOPCIFamily`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### ACPI_SMC_PlatformPlugin

- `IOClass` — `"ACPI_SMC_PlatformPlugin"`
- `IOProviderClass` — `"AppleACPICPU"`
- `IOPropertyMatchKeys` — `["IOCPUNumber"]`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
