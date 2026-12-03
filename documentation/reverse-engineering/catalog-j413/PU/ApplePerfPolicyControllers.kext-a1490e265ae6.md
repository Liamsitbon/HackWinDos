# ApplePerfPolicyControllers.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/ApplePerfPolicyControllers.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.ApplePerfPolicyControllers`.
- Version: `1`.
- Declared executable: `ApplePerfPolicyControllers`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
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

### AMCPerfController

- `IOClass` — `"AMCPerfController"`
- `IOProviderClass` — `"AppleARMCPUPerformanceServiceNub"`
- `IONameMatch` — `"amc-perf-controller"`
- `observed_classes` — `[]`

### CUPerfController

- `IOClass` — `"CUPerfController"`
- `IOProviderClass` — `"AppleARMCPUPerformanceServiceNub"`
- `IONameMatch` — `"cu-perf-controller"`
- `observed_classes` — `[]`

### FBPerfController

- `IOClass` — `"FBPerfController"`
- `IOProviderClass` — `"AppleARMCPUPerformanceServiceNub"`
- `IONameMatch` — `"fb-perf-controller"`
- `observed_classes` — `[]`

### GPUPerfController

- `IOClass` — `"GPUPerfController"`
- `IOProviderClass` — `"AppleARMCPUPerformanceServiceNub"`
- `IONameMatch` — `"gpu-perf-controller"`
- `observed_classes` — `[]`

### PMCPerfController

- `IOClass` — `"PMCPerfController"`
- `IOProviderClass` — `"AppleARMCPUPerformanceServiceNub"`
- `IONameMatch` — `"pmc-perf-controller"`
- `observed_classes` — `[]`

### QoSPerfController

- `IOClass` — `"QoSPerfController"`
- `IOProviderClass` — `"AppleARMCPUPerformanceServiceNub"`
- `IONameMatch` — `"qos-perf-controller"`
- `observed_classes` — `[]`

### TestPerfController

- `IOClass` — `"TestPerfController"`
- `IOProviderClass` — `"AppleARMCPUPerformanceServiceNub"`
- `IONameMatch` — `"test-perf0"`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
