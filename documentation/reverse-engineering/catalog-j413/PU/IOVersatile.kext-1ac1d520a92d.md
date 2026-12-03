# IOVersatile.kext

Priority **PU** · Unclassified, pending evidence.

Family **unknown**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/Extensions/IOVersatile.kext`.
- Component kind: `kext`.
- Bundle identifier: `com.apple.driver.IOVersatile`.
- Version: `2.51`.
- Declared executable: `IOVersatile`.
- Loaded kernel ID: no.
- Kernel fileset entry: no.
- Bundle manifest: `Contents/Info.plist`.

## Dependencies and matching

- Declared kernel dependency `com.apple.driver.AppleSMC`.
- Declared kernel dependency `com.apple.iokit.IOAudio2Family`.
- Declared kernel dependency `com.apple.iokit.IOHIDFamily`.
- Declared kernel dependency `com.apple.iokit.IOSerialFamily`.
- Declared kernel dependency `com.apple.kpi.bsd`.
- Declared kernel dependency `com.apple.kpi.iokit`.
- Declared kernel dependency `com.apple.kpi.libkern`.
- Declared kernel dependency `com.apple.kpi.mach`.
- Declared kernel dependency `com.apple.kpi.private`.

### IOVersatileAudioController

- `IOClass` — `"IOVersatileAudioController"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"ioversatile-audio-controller"`
- `observed_classes` — `[]`

### IOVersatileAudioPort

- `IOClass` — `"IOVersatileAudioPort"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"ioversatile-audio"`
- `observed_classes` — `[]`

### IOVersatileButtons

- `IOClass` — `"IOVersatileButtons"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"ioversatile-buttons"`
- `observed_classes` — `[]`

### IOVersatileConnectorSerial

- `IOClass` — `"IOVersatileConnectorSerial"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"uart-1,samsung"`
- `IOPropertyMatchKeys` — `["ioversatile-connector-uart"]`
- `observed_classes` — `[]`

### IOVersatileGenericAudioAmp

- `IOClass` — `"IOVersatileGenericAudioAmp"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["audio-control,generic", "audio-control,ioversatile"]`
- `observed_classes` — `[]`

### IOVersatileHID

- `IOClass` — `"IOVersatileHID"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"ioversatile-hid"`
- `observed_classes` — `[]`

### IOVersatileHWA

- `IOClass` — `"IOVersatileHWA"`
- `IOProviderClass` — `"IOResources"`
- `observed_classes` — `[]`

### IOVersatileI2CHWController

- `IOClass` — `"IOVersatileI2CHWController"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"ioversatile,i2c"`
- `observed_classes` — `[]`

### IOVersatileMAX98357Audio

- `IOClass` — `"IOVersatileMAX98357Amp"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["audio-control,max98357"]`
- `observed_classes` — `[]`

### IOVersatileMicroController

- `IOClass` — `"IOVersatileMicroController"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"ioversatile,nrf"`
- `observed_classes` — `[]`

### IOVersatileNub

- `IOClass` — `"IOVersatileNub"`
- `IOProviderClass` — `"IOResources"`
- `observed_classes` — `[]`

### IOVersatilePWMFPWMV2

- `IOClass` — `"IOVersatilePWMFPWMV2"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"pwm,ioversatile"`
- `observed_classes` — `[]`

### IOVersatilePinController

- `IOClass` — `"IOVersatilePinController"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `["ioversatile-pin", "ioversatile-pin-aop0", "ioversatile-pin-smc", "ioversatile-pin-mtp", "ioversatile-pin-nub"]`
- `observed_classes` — `[]`

### IOVersatileSPIHWController

- `IOClass` — `"IOVersatileSPIHWController"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"ioversatile,spi"`
- `observed_classes` — `[]`

### IOVersatileSerial

- `IOClass` — `"IOVersatileSerial"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"ioversatile-serial"`
- `observed_classes` — `[]`

### IOVersatileSoftBitstreamManager

- `IOClass` — `"IOVersatileSoftBitstreamManager"`
- `IOProviderClass` — `"IOResources"`
- `observed_classes` — `[]`

### IOVersatileSoftPWM

- `IOClass` — `"IOVersatileSoftPWM"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"ioversatile,softpwm"`
- `observed_classes` — `[]`

### IOVersatileSoftSerial

- `IOClass` — `"IOVersatileSoftSerial"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"ioversatile-soft-serial"`
- `observed_classes` — `[]`

### IOVersatileSyncDriver

- `IOClass` — `"IOVersatileSyncDriver"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"msg-mapper"`
- `observed_classes` — `[]`

### IOVersatileT8101GPIOAccessor

- `IOClass` — `"IOVersatileT8101GPIOAccessor"`
- `IOProviderClass` — `"AppleARMIODevice"`
- `IONameMatch` — `"gpio,t8101"`
- `observed_classes` — `[]`

## Windows boundary

Identify the owning provider, dependency chain and binary before assigning a hardware role or Windows model.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)
