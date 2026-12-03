# IOAVBDiscoveryPlugin.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/IOAVBFamily.kext/Contents/PlugIns/IOAVBDiscoveryPlugin.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.plugin.IOAVBDiscoveryPlugin`.
- Version: `1520.3`.
- Declared executable: `IOAVBDiscoveryPlugin`.
- Loaded kernel ID: no.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.iokit.IONetworkingFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.

### IOAVB17221EntityDiscovery-Requested

- `IOClass` — `"IOAVB17221EntityDiscovery"`
- `IOProviderClass` — `"IOEthernetInterface"`
- `IOPropertyMatchKeys` — `["Wants17221ADPService"]`
- `observed_classes` — `[]`

### IOAVB17221EntityDiscovery-gPTPPresent

- `IOClass` — `"IOAVB17221EntityDiscovery"`
- `IOProviderClass` — `"IOEthernetInterface"`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
