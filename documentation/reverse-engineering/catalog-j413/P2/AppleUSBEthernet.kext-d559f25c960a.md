# AppleUSBEthernet.kext

Priority **P2** · Filesystem access and daily-use hardware.

Family **network-radio**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/AppleUSBEthernet.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.usb.ethernet.asix`.
- Version: `5.0.0`.
- Declared executable: `AppleUSBEthernet`.
- Loaded kernel ID: no.
- Kernel fileset entry: yes.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.usb.AppleUSBHostCompositeDevice`.
- Declared kernel dependency `com.apple.driver.usb.networking`.
- Declared kernel dependency `com.apple.iokit.IONetworkingFamily`.
- Declared kernel dependency `com.apple.iokit.IOUSBHostFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.

### Apple AX88772a

- `IOClass` — `"AppleUSBEthernetControllerAX88772A"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### Apple AX88772a Device

- `IOClass` — `"AppleUSBHostCompositeDevice"`
- `IOProviderClass` — `"IOUSBHostDevice"`
- `observed_classes` — `[]`

### Asix AX88178

- `IOClass` — `"AppleUSBEthernetControllerAX88178"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### Asix AX88178 Device

- `IOClass` — `"AppleUSBHostCompositeDevice"`
- `IOProviderClass` — `"IOUSBHostDevice"`
- `observed_classes` — `[]`

### Asix AX88772

- `IOClass` — `"AppleUSBEthernetControllerAX88772A"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### Asix AX88772 Device

- `IOClass` — `"AppleUSBHostCompositeDevice"`
- `IOProviderClass` — `"IOUSBHostDevice"`
- `observed_classes` — `[]`

### Asix AX88772a

- `IOClass` — `"AppleUSBEthernetControllerAX88772A"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### Asix AX88772a Device

- `IOClass` — `"AppleUSBHostCompositeDevice"`
- `IOProviderClass` — `"IOUSBHostDevice"`
- `observed_classes` — `[]`

### Belkin F5D5055

- `IOClass` — `"AppleUSBEthernetControllerAX88178"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### Belkin F5D5055 Device

- `IOClass` — `"AppleUSBHostCompositeDevice"`
- `IOProviderClass` — `"IOUSBHostDevice"`
- `observed_classes` — `[]`

### Buffalo LUA-U2-GT

- `IOClass` — `"AppleUSBEthernetControllerAX88178"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### Buffalo LUA-U2-GT Device

- `IOClass` — `"AppleUSBHostCompositeDevice"`
- `IOProviderClass` — `"IOUSBHostDevice"`
- `observed_classes` — `[]`

### IO-DATA ETG-US2

- `IOClass` — `"AppleUSBEthernetControllerAX88178"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### IO-DATA ETG-US2 Device

- `IOClass` — `"AppleUSBHostCompositeDevice"`
- `IOProviderClass` — `"IOUSBHostDevice"`
- `observed_classes` — `[]`

### Linksys USB1000

- `IOClass` — `"AppleUSBEthernetControllerAX88178"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### Linksys USB1000 Device

- `IOClass` — `"AppleUSBHostCompositeDevice"`
- `IOProviderClass` — `"IOUSBHostDevice"`
- `observed_classes` — `[]`

### Linksys USB200M

- `IOClass` — `"AppleUSBEthernetControllerAX88772A"`
- `IOProviderClass` — `"IOUSBHostInterface"`
- `observed_classes` — `[]`

### Linksys USB200M Device

- `IOClass` — `"AppleUSBHostCompositeDevice"`
- `IOProviderClass` — `"IOUSBHostDevice"`
- `observed_classes` — `[]`

## Windows boundary

Verify the attached device and firmware before choosing WiFiCx, NDIS/NetAdapterCx or Bluetooth HCI.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
