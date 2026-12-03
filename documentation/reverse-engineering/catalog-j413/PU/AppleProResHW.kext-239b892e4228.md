# AppleProResHW.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleProResHW.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.AppleProResHW`.
- Version: `627`.
- Declared executable: `AppleProResHW`.
- Loaded kernel ID: yes.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleARMPlatform`.
- Declared kernel dependency `com.apple.iokit.IOSurface`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.
- Declared kernel dependency `com.apple.kpi.unsupported`.

### apr-a

- `IOClass` — `"AppleProResHW"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["apr,a0", "apr,a1", "apr,a2"]`
- `observed_classes` — `["AppleProResHW"]`

### apr-b

- `IOClass` — `"AppleProResHW"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["apr,b0"]`
- `observed_classes` — `["AppleProResHW"]`

### apr-c

- `IOClass` — `"AppleProResHW"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["apr,c0"]`
- `observed_classes` — `["AppleProResHW"]`

### apr-d

- `IOClass` — `"AppleProResHW"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["apr,d0", "apr,d1", "apr,d2"]`
- `observed_classes` — `["AppleProResHW"]`

### apr-e

- `IOClass` — `"AppleProResHW"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["apr,e0"]`
- `observed_classes` — `["AppleProResHW"]`

### apr-f

- `IOClass` — `"AppleProResHW"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["apr,f0"]`
- `observed_classes` — `["AppleProResHW"]`

### apr-g

- `IOClass` — `"AppleProResHW"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["apr,g0"]`
- `observed_classes` — `["AppleProResHW"]`

### apr-h

- `IOClass` — `"AppleProResHW"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["apr,h0", "apr,h1", "apr,h2"]`
- `observed_classes` — `["AppleProResHW"]`

### apr-i

- `IOClass` — `"AppleProResHW"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["apr,i0"]`
- `observed_classes` — `["AppleProResHW"]`

### apr-j

- `IOClass` — `"AppleProResHW"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["apr,j0", "apr,j1"]`
- `observed_classes` — `["AppleProResHW"]`

### apr-k

- `IOClass` — `"AppleProResHW"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["apr,k0"]`
- `observed_classes` — `["AppleProResHW"]`

### apr-l

- `IOClass` — `"AppleProResHW"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["apr,l0"]`
- `observed_classes` — `["AppleProResHW"]`

### apr-m

- `IOClass` — `"AppleProResHW"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["apr,m0"]`
- `observed_classes` — `["AppleProResHW"]`

### apr-n

- `IOClass` — `"AppleProResHW"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["apr,n0", "apr,n1", "apr,n2"]`
- `observed_classes` — `["AppleProResHW"]`

### apr-o

- `IOClass` — `"AppleProResHW"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["apr,o0"]`
- `observed_classes` — `["AppleProResHW"]`

### apr-p

- `IOClass` — `"AppleProResHW"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["apr,p0"]`
- `observed_classes` — `["AppleProResHW"]`

### apr-q

- `IOClass` — `"AppleProResHW"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["apr,q0"]`
- `observed_classes` — `["AppleProResHW"]`

### apr-r

- `IOClass` — `"AppleProResHW"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["apr,r0", "apr,r1", "apr,r2"]`
- `observed_classes` — `["AppleProResHW"]`

### apr-s

- `IOClass` — `"AppleProResHW"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["apr,s0"]`
- `observed_classes` — `["AppleProResHW"]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
