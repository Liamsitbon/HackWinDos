# AppleSEPManager.kext

Bundle ID: `com.apple.driver.AppleSEPManager`; version `1.0.1`.

Executable in bundle: **False**. Entry in this boot collection: **True**. Available symbol names: **2643**.

The collection entry establishes packaging. Live attachment and protocol evidence are recorded separately below.

## Observed IOKit matching

```json
[
  {
    "IOClass": "AppleSEPManager",
    "IONameMatch": "iop-nub,sep",
    "IOProviderClass": "AppleA7IOPNub",
    "name": "A7IOPNub"
  },
  {
    "IOClass": "AppleSEPARTRequestsService",
    "IONameMatch": "sep-endpoint,artr",
    "IOProviderClass": "AppleSEPDeviceService",
    "name": "ARTRequestsDevice"
  },
  {
    "IOClass": "AppleSEPARTService",
    "IOProviderClass": "AppleSEPManager",
    "name": "ARTService"
  },
  {
    "IOClass": "AppleSEPARTStorageService",
    "IONameMatch": "sep-endpoint,arts",
    "IOProviderClass": "AppleSEPDeviceService",
    "name": "ARTStorageDevice"
  },
  {
    "IOClass": "AppleSEPDebugService",
    "IONameMatch": "sep-endpoint,debu",
    "IOProviderClass": "AppleSEPDeviceService",
    "name": "DebugDevice"
  },
  {
    "IOClass": "AppleSEPHiloService",
    "IONameMatch": "sep-endpoint,hilo",
    "IOProviderClass": "AppleSEPDeviceService",
    "name": "HiloDevice"
  },
  {
    "IOClass": "AppleSEPIntelIOP",
    "IONameMatch": "SEPM",
    "IOProviderClass": "IOPCIDevice",
    "name": "IntelIOP"
  },
  {
    "IOClass": "AppleSEPManager",
    "IONameMatch": "iop-nub,sep",
    "IOProviderClass": "AppleSEPIntelIOPNub",
    "name": "IntelIOPNub"
  },
  {
    "IOClass": "AppleSEPLoggerService",
    "IONameMatch": "sep-endpoint,log",
    "IOProviderClass": "AppleSEPDeviceService",
    "name": "LoggingDevice"
  },
  {
    "IOClass": "AppleSEPPairing",
    "IONameMatch": "sep-endpoint,pair",
    "IOProviderClass": "AppleSEPDeviceService",
    "name": "PairingDevice"
  },
  {
    "IOClass": "AppleSEPTestingService",
    "IONameMatch": "sep-endpoint,unit",
    "IOProviderClass": "AppleSEPDeviceService",
    "name": "TestingDevice"
  },
  {
    "IOClass": "AppleSEPXARTService",
    "IONameMatch": "sep-endpoint,xarm",
    "IOProviderClass": "AppleSEPDeviceService",
    "name": "xARTMasterDevice"
  },
  {
    "IOClass": "AppleSEPXARTService",
    "IONameMatch": "sep-endpoint,xars",
    "IOProviderClass": "AppleSEPDeviceService",
    "name": "xARTSlaveDevice"
  }
]
```

## Dependencies

- `com.apple.driver.AppleA7IOP` >= `1.0.1`
- `com.apple.driver.AppleARMPlatform` >= `1.0.0`
- `com.apple.driver.IODARTFamily` >= `1.0.0`
- `com.apple.driver.IOSlaveProcessor` >= `1.0.0`
- `com.apple.kec.corecrypto` >= `1.0`
- `com.apple.kpi.bsd` >= `8.0`
- `com.apple.kpi.iokit` >= `8.0`
- `com.apple.kpi.libkern` >= `8.0`
- `com.apple.kpi.mach` >= `8.0`
- `com.apple.kpi.private` >= `8.0`
- `com.apple.kpi.unsupported` >= `8.0`

## Live J413 attachment

On Mac14,2, macOS 27.3 build `26C5056a`, the IODeviceTree exposes these five
nodes. The public resource collector decodes address cells, checks each
ancestor's ranges and reports unusual child formats without turning them into
MMIO ranges.

| Node | Live result | Porting significance |
| --- | --- | --- |
| `sep` | `iop-sep,ascwrap-v4`, two translated ranges and four interrupt cells | Application processor interface for the SEP ASC wrapper. The mailbox path in m1n1 derives its address from range 0. |
| `iop-sep-nub` | `iop-nub,sep`, backed by `AppleA7IOPNub` | Provider that the aarch64 SEP manager matches. |
| `dart-sep` | T8110 DART with a 16 KiB register extent | Independent address-translation provider. A future mapped-buffer transport needs its own device/stream and lifetime contract. |
| `mapper-sep` | `iommu-mapper`, four-byte bus property | The collector treats the property as bus metadata. |
| `mesa` | `biosensor,mesa` on `spi2`; two interrupt cells | The 32-byte SPI property is controller-specific. The attached macOS SPI driver gives evidence of the sensor's transport. |

The live IOService tree has two observed providers for
`AppleMesaSEPDriver`: `mesa@0` on `spi2` and `sep-endpoint,sbio` under
`AppleSEPManager`. `AppleBiometricServices` is attached downstream. The
settings bundle in ExtensionKit supplies the UI. The live service tree gives
attachment evidence and the bundle's personalities describe possible matches.
Neither source supplies an authenticated Windows protocol.

[Apple biometric architecture](https://help.apple.com/pdf/security/en_US/apple-platform-security-guide.pdf#page=19) · [Asahi SEP research](https://asahilinux.org/docs/hw/soc/sep/)

## Source-level boot path

1. `m1n1_windows/src/main.c` calls `sep_init()`. The implementation in
   `src/sep.c` allocates a descriptor through `asc_init("/arm-io/sep")`.
   `src/asc.c` resolves the ADT register range and records the ASC mailbox
   window. This call acquires the host-side descriptor.
2. The SEP helper in `src/sep.c` also offers bounded polling for the ROM
   random reply. The callers in `src/kboot.c` use it to populate Linux
   device-tree seed properties. This is a distinct path from handing Mu an
   autonomous Windows payload.
3. `chainload_image()` in `src/chainload.c` copies the inherited `SEPFW`
   extent and adjusts the ADT memory-map reference. The standalone
   `prepare_boot_data()` code in `src/hv_autonomous_runtime.c` then checks
   the Windows guest layout and copies the required boot blob into that
   layout. Neither copy registers a guest biometric device.
4. The current J413 ACPI and Windows driver read-through revealed no
   SEP or Mesa function bound to Windows. Touch ID support would need a
   sensor/firmware service contract across cold boot and resume, and a
   Windows Biometric Driver Interface implementation with matching and
   enrollment supplied by the authenticated device. Legacy Apple and Intel
   provider personalities are not evidence of this contract on J413.

## First Windows-facing checkpoints

| Checkpoint | Evidence needed |
| --- | --- |
| SEP firmware handoff | Correct ADT extent and range validation with repeatable native boot; record status for each checkpoint. |
| Authenticated device presence | A demonstrated, versioned SEP and sensor initialization path with clear mailbox, DMA, reset and resume ownership. |
| WBDI integration | A real ARM64 device bound by the Windows Biometric Service. Validate supported operations, enrollment cancellation and adapter errors against the actual device. |
| Windows Hello enrollment and matching | Reproducible enrollment and verification on this Mac, with timeout and restart exercised. Enhanced Sign-in Security has separate hardware and attestation requirements. |

WBDI supplies the Windows driver interface. Apple documents that the Secure
Enclave performs matching and enrollment. A generic RTKit transport or an
IOKit personality does not implement either endpoint contract. The current
status is live macOS inventory and boot-source analysis.

[Microsoft WBDI](https://learn.microsoft.com/en-us/windows-hardware/drivers/biometric/) · [Windows Hello device requirements](https://learn.microsoft.com/en-us/windows-hardware/design/device-experiences/windows-hello-fingerprint-authentication) · [Enhanced Sign-in Security](https://learn.microsoft.com/en-us/windows/security/hardware-security/enhanced-sign-in-security)

Metadata SHA-256: `7d41d9fca4a4f9ba21f90a245cef066b660401b4443dc7a204d577cc2edfb047`.

Raw bundles, complete symbols and kernel collections are stored under `.local/kext-research/`, excluded from Git.
