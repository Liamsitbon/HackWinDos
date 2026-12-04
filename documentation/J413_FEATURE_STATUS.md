# J413 requests and verification status

Last reviewed on 2026-12-04 for the 13-inch MacBook Air M2 (Mac14,2 / J413).

Update this file when the owner adds a request, and update the corresponding
row after each build or physical test. Keep the observations that justify
status changes in [the experiment ledger](../investigation/EXPERIMENTS.md).
The requested target is native boot on this Mac, from the existing Asahi
startup environment. Stay on the fork's `main` branch, retain no-proxy boot,
and preserve the SanDisk's existing partitions and files.

- **Passed** means the acceptance check in that row completed on J413.
- **Partial** names an observed checkpoint, source port, build, or diagnostic.
- **Failed** names a physical acceptance check with a negative result.
- **Open** means there is no implementation or physical result for the requested feature.

## Native boot and hardware

| Request | Status and current evidence | Acceptance check |
| --- | --- | --- |
| Boot the Asahi stub and fork's no-proxy payload to Mu | **Passed** for the photographed run. Mu executed its Windows boot selector after the owner installed the diagnostic binary. | Reach Mu from the HackWinDos startup entry without an interactive proxy. |
| Windows Setup from the SanDisk on USB1 | **Failed**. UsbBus bound, but the final USB1 xHCI snapshot showed both root ports disconnected. macOS enumerates the same SSD on USB1. | EFI sees a connected port, then USB I/O, USB-backed Block I/O, FAT and the ARM64 loader. Windows enters Setup and reads the source media. |
| Boot eligible EFI files from available filesystems | **Partial**. The USB stage scans suitable USB-backed filesystems for the case-insensitive ARM64 fallback path. A known fixed-volume Setup fallback is separate. General arbitrary EFI entry selection remains open. | Offer bootable ARM64 EFI applications from supported visible volumes without requiring a working input device for default boot. |
| Preserve the external SSD and existing setup/install partitions | **Passed** for this diagnostic work. Windows source remains on `WINSETUP` and the existing destination on `WINTARGET`. | Both partitions and existing files remain readable after each firmware update. |
| Persistent boot diagnostics readable from macOS | **Partial**. Both forked m1n1 slots were prepared during installation. The USB UEFI log is zero-filled and the photo reports `phase log not saved: Not Found`. A new privileged raw read is needed to check whether m1n1 wrote its slots. | Compare the independently recovered bootstrap, loader and UEFI checkpoints after the next unsuccessful boot. |
| UEFI Boot branding, stage text, progress, and kernel output | **Partial**. Boot-stage diagnostics appear. Polished progress, display handoff, and continuous Windows kernel output remain open. | Readable progress follows real checkpoints without fake logos, prolonged blank frames or clipped failure text. |
| Built-in keyboard and trackpad | **Partial**. DockChannel/VHF Windows source exists. An earlier operator report observed no built-in input in Recovery. | Both devices usable in Setup and desktop after a cold boot, with input tested again after wake. |
| Xbox controller for recovery input | **Open**. No physical UEFI input result. | Verify input in the boot selection/recovery context with the actual controller and connection. |
| Internal storage, external USB and APFS access | **Partial**. Internal EFI is usable by the boot chain and a synthetic NVMe path exists. USB Setup failed. Native ANS driver and APFS Windows integration remain open. | In Windows, verify representative I/O and reboot integrity on a designated test volume. Qualify APFS read-only first. |
| Wi‑Fi | **Open** for Windows. The Asahi comparison supports the board's Wi‑Fi and identifies a plausible implementation to study. | On the built-in adapter, connect on supported bands, transfer data, and reconnect after sleep. |
| Bluetooth | **Open** for Windows. Separate HCI transport, firmware startup and coexistence must be demonstrated. | Pair and reconnect HID and audio devices. Exercise BLE, Classic, Wi‑Fi coexistence and wake. |
| Headphone, microphone and internal speaker audio | **Open** for Windows. The audio route uses separate AOP/RTKit, clock, codec, DMA and amplifier work. | Play and record on each physical route. Internal speaker playback requires verified model-specific protection and fault behavior. |
| Sleep, wake, lid, battery, charging and thermal control | **Open** for Windows. No native suspend/resume test is recorded. | Record available sleep states, repeated lid-close/open and manual wake, network/audio/input/storage recovery, battery reporting and thermal behavior. |
| GPU acceleration, internal panel, brightness and external displays | **Partial**. UEFI video output is visible. G14G Windows acceleration and runtime display controls are unqualified. | Verify WDDM hardware rendering and presentation, brightness control and external display independently, including resume. |
| Camera, media engines, neural accelerator, USB4 and accessories | **Open** for Windows. | Capture video/audio, exercise the platform engines and test each accessory stack on the hardware that uses it. |
| SEP / Touch ID | **Partial**. Live macOS SEP/Mesa provider mapping and firmware handoff analysis exist. Windows biometric driver and enrollment remain open. | Verify Windows Biometric Service binding, real enrollment and matching, and resume on J413. |
| Per-kext and system-file research, other forks, Aurora samples | **Partial**. The ranked catalog, upstream research and sample index are checked in. Per-file protocol recovery, additional upstream integrations and broad Windows porting remain open. | For each item, tie an observed hardware resource or software dependency to code and a reproducible test before advancing its status. |

[Asahi M2 feature table](https://asahilinux.org/docs/platform/feature-support/m2/) · [J413 hardware research](reverse-engineering/catalog-j413/HARDWARE-STACKS.md) · [SEP and Mesa](reverse-engineering/coprocessors/AppleSEPManager.kext.md)

### Driver verification on Windows

After Setup succeeds, run `./scripts/collect-j413-runtime.ps1 -OutputPath ./j413-runtime.json` on Windows to
record PnP enumeration, network adapter status, sound endpoints and the
available sleep/wake diagnostics. The report is local. The functional tests
in the table still require exercising each device. WiFiCx/NDIS, the Windows
Bluetooth stack and ACX define distinct integration boundaries.

[Microsoft WiFiCx](https://learn.microsoft.com/en-us/windows-hardware/drivers/netcx/wifi-wdf-class-extension-wificx) · [Microsoft Bluetooth driver documentation](https://learn.microsoft.com/en-us/windows-hardware/drivers/bluetooth/) · [Microsoft ACX](https://learn.microsoft.com/windows-hardware/drivers/audio/acx-audio-class-extensions-overview)

## Application translation and Apple interoperability

| Request | Status and what has to work | Acceptance check |
| --- | --- | --- |
| Rosetta working alongside Prism | **Partial** for research and executable inspection. Prism is integrated in Windows on Arm. Rosetta has separate loader, ABI, exception, and cache contracts. ARM64EC is the public way for native ARM64EC modules to share a process with x64 modules under Prism. A Rosetta port or bridge is **open**. | Run matched ARM64, x86 and x64 workloads on J413 and test an ARM64EC host loading an existing x64 plugin. A Rosetta integration would need its own independently tested Windows ABI and runtime contract. |
| AirDrop interoperability with iPad/iPhone/macOS | **Open**. Research split is an AWDL-capable link plus discovery and file-transfer services. Basic Wi‑Fi, Windows Nearby Sharing and an ordinary LAN transfer exercise different interfaces. | Discover an actual Apple device and transfer a test file both ways via its built-in AirDrop UI, with receiver confirmation and byte-identical contents. |
| Windows desktop mirrored or extended onto iPad (Sidecar direction) | **Open**. The Windows path needs an IddCx/display producer, video transport, and compatible reception on the iPad. Genuine Sidecar interoperability needs the Apple session and input contract. | Display the Windows desktop on iPad in mirror and extend modes, verify input if enabled, then confirm disconnect restores the display layout. |
| iPad mirrored onto Windows on the Mac (AirPlay receiver direction) | **Open**. Discovery, receiver negotiation and audio/video rendering are distinct from the Sidecar direction. | The Windows receiver appears in the iPad's built-in Screen Mirroring control and displays a non-protected test screen with stable video and sound. |
| Universal Clipboard | **Open**. Apple's implementation requires Continuity prerequisites including the same Apple Account and Handoff. A compatible Windows service needs verified peer identity, opt-in and valid pasteboard semantics. | Copy non-sensitive text and an image in both directions using the native clipboard controls, and verify behavior with sharing disabled or when the device disconnects. |

[Rosetta / Prism research and PE samples](reverse-engineering/catalog-j413/ROSETTA.md) · [Apple Continuity requirements](https://support.apple.com/en-sg/108046) · [Apple Universal Clipboard](https://support.apple.com/en-us/102430) · [OWL AWDL implementation](https://github.com/seemoo-lab/owl) · [OpenDrop transfer implementation](https://github.com/seemoo-lab/opendrop)

## Request log

- **2026-12-04** — Preserve the repeated USB1 boot failure and the two photos.
  Verify Wi‑Fi, Bluetooth, sound, sleep/wake and the rest of the hardware in
  Windows. Continue Rosetta/Prism work. Add AirDrop interoperability, both
  screen-mirroring directions with iPad and cross-device copy/paste. Keep every
  new project request here and mark it individually as passed, partial, failed
  or open.
