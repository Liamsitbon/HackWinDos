# AppleDCPDPTXProxy.kext

Priority **P1** · Built-in input, graphics and coprocessor transport.

Family **display-gpu**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleDCPDPTXProxy.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleDCPDPTXProxy`.
- Version: `1.0.0`.
- Declared executable: `AppleDCPDPTXProxy`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleDCP`.
- Declared kernel dependency `com.apple.driver.AppleFirmwareKit`.
- Declared kernel dependency `com.apple.driver.DCPAVFamilyProxy`.
- Declared kernel dependency `com.apple.driver.DCPDPFamilyProxy`.
- Declared kernel dependency `com.apple.iokit.IOAVFamily`.
- Declared kernel dependency `com.apple.iokit.IOAccessoryManager`.
- Declared kernel dependency `com.apple.iokit.IODisplayPortFamily`.
- Declared kernel dependency `com.apple.iokit.IOHDCPFamily`.
- Declared kernel dependency `com.apple.iokit.IOPortFamily`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.

### AppleDCPDPTXRemoteHDCPAuthSessionProxy

- `IOClass` — `"AppleDCPDPTXRemoteHDCPAuthSessionProxy"`
- `IOProviderClass` — `"AFKEndpointInterface"`
- `IOPropertyMatchKeys` — `["EPICName"]`
- `observed_classes` — `[]`

### AppleDCPDPTXRemoteHDCPInterfaceProxy

- `IOClass` — `"AppleDCPDPTXRemoteHDCPInterfaceProxy"`
- `IOProviderClass` — `"AFKEndpointInterface"`
- `IOPropertyMatchKeys` — `["EPICName"]`
- `observed_classes` — `["AppleDCPDPTXRemoteHDCPInterfaceProxy"]`

### AppleDCPDPTXRemotePortProxy

- `IOClass` — `"AppleDCPDPTXRemotePortProxy"`
- `IOProviderClass` — `"AFKEndpointInterface"`
- `IOPropertyMatchKeys` — `["EPICName"]`
- `observed_classes` — `["AppleDCPDPTXRemotePortProxy"]`

### AppleDCPLPDPTXPortProxy

- `IOClass` — `"AppleDCPLPDPTXPortProxy"`
- `IOProviderClass` — `"AFKEndpointInterface"`
- `IOPropertyMatchKeys` — `["EPICName"]`
- `observed_classes` — `[]`

## Windows boundary

Qualify DCP scanout separately from G14G rendering. WDDM needs the matching firmware, UAT mappings, queues/fences and user-mode driver.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
