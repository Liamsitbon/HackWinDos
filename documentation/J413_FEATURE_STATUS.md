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

Use the [GitHub checkbox lists](J413_CHECKLIST.md) for step-by-step testing
and physical acceptance evidence.

## Native boot and hardware

| Request | Status and current evidence | Acceptance check |
| --- | --- | --- |
| Boot the Asahi stub and fork's no-proxy payload to Mu | **Passed** for the photographed run. Mu executed its Windows boot selector after the owner installed the diagnostic binary. | Reach Mu from the HackWinDos startup entry without an interactive proxy. |
| Dedicated Windows Setup partition on the internal Mac SSD | **Partial**. The FAT32 partition and 964 payload files were verified in macOS. The installer checks that the build and the Setup media reference the same GPT UUID. | Reach Setup with the SanDisk disconnected and confirm WinPE reads both split WIM parts. |
| Windows Setup from the SanDisk on USB1 | **Failed**. UsbBus bound, but the final USB1 xHCI snapshot showed both root ports disconnected. macOS enumerates the same SSD on USB1. | EFI sees a connected port, then USB I/O, USB-backed Block I/O, FAT and the ARM64 loader. Windows enters Setup and reads the source media. |
| UEFI boot menu and 30-second automatic choice | **Partial**. Host tests cover live USB additions and removals, rescan, internal selection and automatic boot without keyboard input. | Observe the menu, target labels and no-input countdown on J413. Verify USB and internal targets using the physical device. |
| Boot eligible EFI files from available filesystems | **Partial**. The USB stage scans suitable USB-backed filesystems for the case-insensitive ARM64 fallback path. A known fixed-volume Setup fallback is separate. General arbitrary EFI entry selection remains open. | Offer bootable ARM64 EFI applications from supported visible volumes without requiring a working input device for default boot. |
| Preserve the external SSD and existing setup/install partitions | **Passed** for this diagnostic work. Windows source remains on `WINSETUP` and the existing destination on `WINTARGET`. | Both partitions and existing files remain readable after each firmware update. |
| Persistent boot diagnostics readable from macOS | **Partial**. Both m1n1 logs persisted and were read back on J413 in EXP-078. The EFI phase log is still missing. | Compare the independently recovered bootstrap, loader and UEFI checkpoints after the next unsuccessful boot. |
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
record PnP enumeration, driver signatures, USB bindings, CPU topology, network,
sound, battery, display, disks, filesystems, wake-armed devices and current power requests. The report is local. The functional tests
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

## Detailed hardware coverage

These rows expand the grouped entries above into individual tests. Priority
is determined by dependencies: boot and storage first, then input and
stability, then optional devices and applications.

| Capability | Status and required J413 result |
| --- | --- |
| Cold USB boot with a drive already connected | **Failed**. See the USB1 photos in the experiment ledger. Recover a loader from the same preconnected SanDisk. |
| USB-C cable orientation and post-boot hot-plug | **Open**. Test both plug orientations, both physical ports, and reconnect after the Windows driver loads. |
| USB 2 high speed and USB 3 SuperSpeed | **Open**. Verify negotiated speed, sustained transfer and reconnect for each class. |
| USB mass storage BOT, UASP, and USB optical/card adapters | **Open**. Verify each supported transport against a known device and compare data after reconnect. |
| USB HID, game controllers and USB audio | **Open**. Exercise keyboard, mouse, Xbox controller, microphone and audio endpoints individually. |
| MagSafe 3, USB-C PD, bus power and charging | **Open**. Verify AC attach, charge/undock events, port power and orientation without changing charge limits. |
| USB4 / Thunderbolt enumeration and tunneled PCIe | **Open**. Verify a dock and each downstream function, plus removal and wake. |
| USB-C DisplayPort Alt Mode and dock video | **Open**. Confirm direct and docked display negotiation, modes, hot-plug and recovery after unplug. |
| DisplayPort and HDMI audio through adapters | **Open**. Verify audio device selection, disconnect and suspend/resume with an actual display. |
| Internal SSD discovery, TRIM and flush | **Partial**. A synthetic NVMe bridge exists. Verify ordinary I/O before enabling trim or measuring write durability. |
| GPT, FAT32, exFAT, NTFS and APFS | **Partial**. Existing native Setup media and read-only APFS research cover some paths. Verify each filesystem separately and qualify read-only APFS against an image first. |
| WinPE Recovery, Windows Boot Manager, first reboot and OOBE | **Open** for the current build. Verify installed Windows restarts from its target volume and reaches initial setup. |
| Recovery and firmware rollback | **Partial**. Host installer keeps a verified previous payload. Exercise a complete recovery and boot the previous image when a physical rollback is needed. |
| Secure Boot policy, TPM, Windows Hello and BitLocker | **Open** as Windows features. Confirm real ACPI/platform contracts and recovery credentials before enabling protective state. |
| Core topology, interrupts, timers and PSCI | **Partial**. Mu reaches BDS. Verify Windows scheduling across all cores, interrupt delivery and restart under sustained load. |
| P/E scheduling, CPU frequency, idle residency | **Open** for Windows. Compare core placement, clocks, throughput, idle draw and stability on battery and AC. |
| Battery gauge, charging state and AC adapter reporting | **Open** for Windows. Verify percentage, charge/discharge and transitions with known good sensors. |
| Lid, power button, power-off, reboot, hibernation and standby | **Open** for Windows. Exercise each separately. Record sleep states, wake source and device recovery. |
| Thermal sensors and fanless throttling | **Open** for Windows. Validate sensor scaling and sustained power/temperature behavior under CPU, GPU and combined workloads. |
| Keyboard layout, modifiers, function row, backlight and ambient light | **Open** for Windows. Verify native input and then each control, including automatic brightness policies. |
| Precision touchpad, gestures, palm rejection and haptics | **Partial**. Source-only input work exists. Validate click, drag and multi-finger input, then precision features under Windows. |
| Panel scanout, native resolution, brightness and color | **Partial**. UEFI output observed. Verify native mode, brightness control, color profile and window transitions with the Windows driver. |
| WDDM, Direct3D, Vulkan, OpenGL and compute | **Partial**. Graphics research and host code exist. Prove hardware queue submission and presentation, then validate each exposed API separately. |
| GPU memory residency, TDR recovery and power | **Open** on J413 Windows. Exercise workload eviction, display recovery, sleep/resume and battery behavior. |
| Media decode, encode and capture | **Open**. Verify H.264 and HEVC functions independently. Evaluate ProRes and supported media APIs separately. |
| Camera and image signal processor | **Open**. Verify 1080p capture, privacy indication, suspend, video conferencing and unplug/restart behavior. |
| Neural Engine | **Open**. Identify the public Windows execution boundary and verify actual inference output on the device. |
| Speakers, headphone detect and microphones | **Open**. Verify each analog/digital route. Establish protection before speaker playback. |
| Wi‑Fi 2.4/5 GHz, security, throughput and resume | **Open**. Verify each supported band, normal network security, reconnect and coexistence. |
| Wired network via supported adapters, Wi‑Fi Direct and hotspot | **Open**. Verify each bus and peer mode independently. |
| Classic Bluetooth, BLE, HID, headset and reconnect | **Open**. Check the actual roles one at a time, including paired-device persistence and sleep/wake. |
| Print/scan, MIDI, accessibility devices and external peripherals | **Open** for J413 qualification. Use representative Windows class-driver devices after runtime I/O works. |
| Staged update, installer, rollback and diagnostic export | **Partial**. Bootstrap builds and host verification exist. Qualify recovery and repeated update/rollback on the board. |

[Apple J413 hardware specification](https://support.apple.com/en-us/111867) · [Asahi M2 support by component](https://asahilinux.org/docs/platform/feature-support/m2/) · [Microsoft Modern Standby validation](https://learn.microsoft.com/en-us/windows-hardware/design/device-experiences/overview-of-modern-standby-validation)

## Detailed Windows, integration and Continuity coverage

| Capability | Status and acceptance criterion |
| --- | --- |
| ARM64 Windows applications | **Open** for a physical J413 run. Execute a native test and a real desktop app after OOBE. |
| x86 and x64 Prism workloads, ARM64EC and ARM64X | **Partial**. Static sample classification exists. Measure architecture, matching outputs and host/plugin calls on the real Windows install. |
| Rosetta/macOS application ABI interoperability | **Open** for execution. Loader and translation research is documented. Verify the binary, OS API dependencies and lifecycle independently of Windows x86 compatibility. |
| Games, controller APIs, graphics compatibility, and packaged apps | **Open**. Verify representative native and translated apps, gamepad input and GPU rendering. Kernel extensions of applications need ARM64 builds. |
| AirDrop file send and receive | **Open**. Verify Apple discovery and a byte-identical transfer in each direction with explicit approval on the receiving device. |
| AirPlay receiver and sender | **Open**. Verify iPad screen/video/audio arriving in Windows and Windows sending to a supported receiver as separate paths. |
| Sidecar mirror and extended display | **Open**. Validate both modes, reconnect, display topology recovery, and input including Apple Pencil if supported. |
| Universal Clipboard | **Open**. Verify opt-in transfer, expiration, text and images in both directions on paired devices. |
| Handoff | **Open**. Resume a sample activity bidirectionally in a participating app with explicit device identity. |
| Universal Control | **Open**. Confirm keyboard, pointer and drag/drop across device boundaries independently of display mirroring. |
| Continuity Camera, document scan, sketch and markup | **Open**. Verify camera and microphone separately from importing drawings, photos and scans. |
| Instant Hotspot | **Open**. Verify authorized discovery, connect and disconnect from the other device. |
| iPhone Mirroring, iPhone widgets and notifications | **Open**. Qualify device support and native session availability on the user's devices. |
| Call relay and SMS forwarding | **Open**. Verify test communication on an explicitly paired device. |
| Apple Watch Auto Unlock and approval | **Open**. Requires an authenticated device and OS contract. Validate actual success and rejection paths. |
| Apple Pay, Wallet hand-off and device-backed identity | **Open**. Track availability through supported identity/payment APIs. |
| Vision Pro display and view mirroring | **Open**. Confirm each direction with supported devices and separate session/display tests. |
| iCloud files, photos, passwords and device sync | **Open** on J413. Evaluate supported Windows applications and each sync surface after native boot. |
| Files, clipboard and display with standard cross-platform protocols | **Open**. Report interoperability tests under their actual protocol names. Apple integration remains independently tracked. |
| Accessibility and Windows desktop integration | **Open**. Verify Narrator, on-screen keyboard, magnification, display scaling and language input on the real system. |

[Apple Continuity feature and device requirements](https://support.apple.com/en-gb/108046) · [Windows on Arm compatibility](https://learn.microsoft.com/en-us/windows/arm/faq) · [Microsoft indirect display driver model](https://learn.microsoft.com/en-us/windows-hardware/drivers/display/indirect-display-driver-model-overview)

## Additional acceptance checks

| Capability | Status and required J413 result |
| --- | --- |
| Read back both m1n1 checkpoints from macOS | **Passed** in EXP-078. The owner recovered the bootstrap and loader snapshots from the installed image. |
| Read back the UEFI phase log after a failed USB boot | **Failed** in the recorded attempt. Verify a new phase record is readable after UEFI exits. |
| CD3217 command recovery | **Partial**. The J413 boot profile now rejects a busy command slot, times out a command that never completes, and reports a failed power-up. Host tests pass. Verify the surrounding USB link and boot checkpoints on the Mac. |
| CD3217 attach timing | **Passed** for the two m1n1 checkpoints in EXP-082. USB1 changed from detached to attached in host/source roles. Correlating these readings with UEFI xHCI on the same attempt remains open. |
| USB filesystem discovery with two drives attached | **Partial**. Host tests add a second volume with the first already visible, prune removed entries, and preserve the list across a temporary enumeration error. Verify both devices on the Mac. |
| Windows Setup inbox USB stack | **Passed** for the offline audit of WinPE image 2 on WINSETUP. Five ARM64 USB driver headers passed and the xHCI INF has an ARM64 model for `PNP0D15`. |
| Windows USB driver binding | **Partial**. The runtime collector reports Config Manager problem codes and the services reported for the controller, hub and storage. Run it after native Setup or desktop boots and confirm read I/O. |
| Warm restart versus cold USB negotiation | **Open**. Compare controller attachment, orientation and role after each power transition. |
| Hub, dock and integrated USB device removal | **Open**. Verify that removing one branch preserves independent devices. |
| NVMe and USB volume stable identity after resume | **Open**. Compare the same test volume before sleep and after wake and verify its contents. |
| Unexpected shutdown and restart from known-good boot image | **Open**. Preserve recovery access and validate the boot selection and logs after an interrupted test. |
| Windows graphics driver restart and external display mode changes | **Open**. Record whether the desktop and internal panel recover after a normal mode change or driver reset. |
| Display rotation, scaling and color profile | **Open**. Verify the advertised modes without relying on UEFI's framebuffer mode alone. |
| Bluetooth coexistence while audio and Wi-Fi are active | **Open**. Verify uninterrupted playback and input while transferring data on Wi-Fi. |
| Windows battery and wake diagnostics | **Partial**. Runtime collector reports battery, power requests and wake-enabled devices. Windows hardware results are pending. |
| Windows disk and display diagnostics | **Partial**. Runtime collector reports controller modes and storage bus and sector information. Verify the reported states on the physical Windows installation. |
| Timekeeping, RTC and time-zone handoff | **Open**. Verify monotonic timing through standby and correct time after switching between Windows and macOS. |
| Driver package install, update, removal and rollback | **Open** for J413 Windows. Check signing, version, PnP state and reboot behavior per driver. |
| Accessibility and input before sign-in | **Open**. Confirm built-in keyboard, trackpad and on-screen input in installer, recovery and sign-in contexts. |
| USB-C audio adapters and dual-role docks | **Open**. Test ordinary playback, recording and independent disconnect and resume. |

## Request log

- **2026-12-04, boot.bin installer** — Add a Finder-launchable installer
  for the recorded internal Setup build, with an optional read-only preflight.

- **2026-12-04, internal Windows Setup** — Add a dedicated Setup source
  partition on the Mac alongside the existing SanDisk media. Continue native
  boot work and record installation and firmware checks. [EXP-085](../investigation/EXPERIMENTS.md#exp-20261204-j413-085--dedicated-internal-windows-setup-media)

- **2026-12-04, USB and driver follow-up** — Continue J413 driver work,
  prioritize USB, and add specific progress boxes for Setup, firmware and
  Windows driver binding. [EXP-084](../investigation/EXPERIMENTS.md#exp-20261204-j413-084--live-usb-menu-discovery-and-windows-usb-evidence)

- **2026-12-04, task lists** — Add visible GitHub checkboxes and work on
  the pending USB media and Windows runtime verification steps.

- **2026-12-04, remaining gaps** — Add explicit status for unnamed,
  unplanned and previously grouped scenarios. Integrate additional J413
  adaptations and record physical evidence from the attached boot logs.

- **2026-12-04, scope expansion** — Enumerate relevant hardware, operating
  system, software and Apple interoperability features even when the owner
  did not name them individually. Publish the expanded status on `main` and
  proceed with the first testable boot blocker.
- **2026-12-04** — Preserve the repeated USB1 boot failure and the two photos.
  Verify Wi‑Fi, Bluetooth, sound, sleep/wake and the rest of the hardware in
  Windows. Continue Rosetta/Prism work. Add AirDrop interoperability, both
  screen-mirroring directions with iPad and cross-device copy/paste. Keep every
  new project request here and mark it individually as passed, partial, failed
  or open.
