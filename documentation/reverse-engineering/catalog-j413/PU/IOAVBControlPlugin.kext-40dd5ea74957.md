# IOAVBControlPlugin.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/IOAVBFamily.kext/Contents/PlugIns/IOAVBControlPlugin.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.plugin.IOAVBControlPlugin`.
- Version: `1520.3`.
- Declared executable: `IOAVBControlPlugin`.
- Loaded kernel ID: no.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.iokit.IOAVBFamily`.
- Declared kernel dependency `com.apple.iokit.IONetworkingFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### IOAVB17221ACMPService

- `IOClass` — `"IOAVB17221ACMPService"`
- `IOProviderClass` — `"IOEthernetInterface"`
- `IOPropertyMatchKeys` — `["Wants17221ACMPService"]`
- `observed_classes` — `[]`

### IOAVB17221AECPService

- `IOClass` — `"IOAVB17221AECPService"`
- `IOProviderClass` — `"IOEthernetInterface"`
- `IOPropertyMatchKeys` — `["Wants17221AECPService"]`
- `observed_classes` — `[]`

### IOAVB1722MAAPService

- `IOClass` — `"IOAVB1722MAAPService"`
- `IOProviderClass` — `"IOEthernetInterface"`
- `IOPropertyMatchKeys` — `["Wants1722MAAPService"]`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
