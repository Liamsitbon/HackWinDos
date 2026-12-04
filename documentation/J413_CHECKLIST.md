# MacBook Air M2 Windows checklist

The [feature register](J413_FEATURE_STATUS.md) keeps requests and detailed
status. Each box here is a specific result. Check it when the named result
has evidence and link that evidence. A software test gets its own checkbox,
separate from using a feature on the Mac. Record cold boot, warm boot, and
Windows build when they affect the result.

## Boot and recovery

- [x] Start the installed no-proxy m1n1 payload and reach Mu in the photographed run. [EXP-076](J413_EFI_LOG.md#usb1-failure-photographed-after-the-early-log-build)
- [x] Recover the bootstrap checkpoint from the internal ESP in macOS. [EXP-078](J413_EFI_LOG.md#physical-readback-and-connector-timing-exp-078)
- [x] Recover the autonomous loader checkpoint from the same ESP. [EXP-078](J413_EFI_LOG.md#physical-readback-and-connector-timing-exp-078)
- [x] Run the clickable boot.bin installer's read-only preflight against the internal Setup and Asahi ESP. [Installer](../scripts/install-j413-boot.command)
- [x] Verify the exact local bootstrap and ESP selection in an installer dry run. [EXP-079](../investigation/EXPERIMENTS.md#exp-20261204-j413-079--bounded-type-c-controller-commands)
- [x] Exercise the UEFI menu's 30-second timeout, no-console-input path, numbered USB selection, internal selection and rescan in the host harness. [EXP-083](J413_EFI_LOG.md#timed-uefi-boot-menu-exp-083)
- [x] Add a second USB filesystem, remove the selected drive and simulate an enumeration failure in the firmware harness. [EXP-084](../investigation/EXPERIMENTS.md#exp-20261204-j413-084--live-usb-menu-discovery-and-windows-usb-evidence)
- [ ] Confirm the menu updates on J413 when a second bootable volume appears or disappears.
- [ ] Verify the menu displays and accepts input on the physical J413.
- [ ] Verify the menu continues to USB-first automatic boot after 30 seconds on J413.
- [ ] Confirm exact installed image identity after a new native attempt.
- [ ] Recover the Mu/UEFI phase log after a failed USB boot.
- [ ] Confirm EFI Shell fallback shows a readable error when there is no boot device.
- [ ] Complete a physical rollback and boot the restored image.
- [ ] Launch and return from an alternate, explicitly selected ARM64 EFI application.
- [x] Exercise USB fallback after a manually selected internal EFI loader fails or returns. [EXP-085](../investigation/EXPERIMENTS.md#exp-20261204-j413-085--dedicated-internal-windows-setup-media)
- [ ] Boot Windows Setup from the dedicated internal FAT32 volume with the SanDisk disconnected.
- [ ] Confirm WinPE can open the internal Setup source and find both split WIM parts.
- [ ] Reach Windows Boot Manager from the SanDisk.
- [ ] Reach the Windows Setup language screen.
- [ ] Read the install image and complete the first Windows reboot.
- [ ] Reach desktop and recover into macOS using Startup Options.

## USB-C and Windows Setup

- [x] Enumerate the SanDisk under USB1 in macOS. [EXP-080](../investigation/EXPERIMENTS.md#exp-20261204-j413-080--checklists-setup-byte-verification-and-runtime-evidence)
- [x] Observe Mu binding UsbBus to the USB1 xHCI host. [EXP-076](J413_EFI_LOG.md#usb1-failure-photographed-after-the-early-log-build)
- [x] Recover one early CD3217 connector and data status from m1n1. [EXP-078](J413_EFI_LOG.md#physical-readback-and-connector-timing-exp-078)
- [x] Exercise the stuck-CD3217-command timeout in the host harness. [EXP-079](J413_EFI_LOG.md#controller-timeout-and-short-report-exp-079)
- [x] Compare the two CD3217 samples from one native boot. CD3217 changed from detached to attached in host/source roles. [EXP-082](J413_EFI_LOG.md#attachment-observed-before-hypervisor-init-exp-082)
- [ ] Capture xHCI root-port status on the same attempt as the confirmed CD3217 attachment.
- [ ] See USB1 report a connected root port with the SSD already plugged in.
- [ ] Confirm an attached USB SSD publishes USB I/O, then USB Block I/O.
- [ ] Confirm the same disk publishes a FAT filesystem handle.
- [ ] Confirm UEFI selects the ARM64 fallback application from WINSETUP.
- [ ] Repeat the attach and boot checks on warm restart.
- [ ] Test both physical USB-C ports and both plug orientations.
- [ ] Verify USB2 and SuperSpeed separately.
- [ ] Verify BOT and UASP separately, including disconnect and reconnect.
- [ ] Verify a powered dock, USB HID, Xbox controller and USB audio independently.
- [ ] Verify USB4 or Thunderbolt downstream devices and tunneled video.

## Setup media and host evidence

- [x] Verify the ARM64 EFI header, BCD header, boot WIM header and SDI header on WINSETUP. [EXP-080](../investigation/EXPERIMENTS.md#exp-20261204-j413-080--checklists-setup-byte-verification-and-runtime-evidence)
- [x] Compare all four of those files byte-for-byte by SHA-256 against MEDIA.json. [EXP-080](../investigation/EXPERIMENTS.md#exp-20261204-j413-080--checklists-setup-byte-verification-and-runtime-evidence)
- [x] Compare both split Windows install files by size and SHA-256. [EXP-080](../investigation/EXPERIMENTS.md#exp-20261204-j413-080--checklists-setup-byte-verification-and-runtime-evidence)
- [x] Verify tests reject a payload mutation with intact headers and missing or unsafe split image entries. [EXP-080](../investigation/EXPERIMENTS.md#exp-20261204-j413-080--checklists-setup-byte-verification-and-runtime-evidence)
- [x] Replay the saved m1n1 report in short-summary mode. [EXP-080](../investigation/EXPERIMENTS.md#exp-20261204-j413-080--checklists-setup-byte-verification-and-runtime-evidence)
- [x] Inspect the Windows Setup WIM and verify the native ARM64 xHCI, UCX, hub, BOT and UASP binary headers. [EXP-084](../investigation/EXPERIMENTS.md#exp-20261204-j413-084--live-usb-menu-discovery-and-windows-usb-evidence)
- [x] Confirm the Windows Setup xHCI INF has an ARM64 model for the J413 ACPI ID `PNP0D15`. [EXP-084](../investigation/EXPERIMENTS.md#exp-20261204-j413-084--live-usb-menu-discovery-and-windows-usb-evidence)
- [x] Create the dedicated internal Setup partition and compare the GPT maps of both disks. [EXP-085](../investigation/EXPERIMENTS.md#exp-20261204-j413-085--dedicated-internal-windows-setup-media)
- [x] Copy the 962 recorded Setup files and both split install parts to internal FAT32, verify their hashes and check the FAT filesystem. [EXP-085](../investigation/EXPERIMENTS.md#exp-20261204-j413-085--dedicated-internal-windows-setup-media)
- [x] Exercise cloning the split WIMs without recopying USB-specific files and fail on changed source bytes. [EXP-085](../investigation/EXPERIMENTS.md#exp-20261204-j413-085--dedicated-internal-windows-setup-media)
- [x] Verify in the host installer test that the Asahi ESP and the firmware's GPT-bound Setup volume have different identities. [EXP-085](../investigation/EXPERIMENTS.md#exp-20261204-j413-085--dedicated-internal-windows-setup-media)
- [ ] Verify Setup media is accessible from within native WinPE.
- [ ] Compare Setup source and Windows target after completing the install.
- [ ] Verify native read-only APFS access against a designated image.

The read-only media audit is
`python3 tools/check_j413_setup.py /Volumes/WINSETUP --verify-payload`.
Its checks apply to the mounted volume and its recorded manifest.

## Windows runtime and drivers

- [x] Exercise reporting of CPU topology, driver signatures and filesystems using mocked Windows providers. [EXP-080](../investigation/EXPERIMENTS.md#exp-20261204-j413-080--checklists-setup-byte-verification-and-runtime-evidence)
- [x] Exercise the Windows USB collector with unbound xHCI, working hub, storage service and PnP error fixtures. [EXP-084](../investigation/EXPERIMENTS.md#exp-20261204-j413-084--live-usb-menu-discovery-and-windows-usb-evidence)
- [ ] Verify that native Windows enumerates `PNP0D15` with the `USBXHCI` service and Config Manager code 0.
- [ ] Verify Windows reports the USB hub and the SanDisk storage transport, then confirm real read I/O.
- [ ] Confirm the Windows USB state after disconnect, reconnect and wake.
- [ ] Collect the first real Windows runtime JSON on J413.
- [ ] Confirm Windows sees eight logical processors and validate interrupt/timer activity under load.
- [ ] Verify the ARM64 driver package list and resolve PnP errors.
- [ ] Type using the built-in keyboard in WinPE and at Windows sign-in.
- [ ] Verify click, drag, scrolling and Precision Touchpad gestures.
- [ ] Verify key backlight and function-row controls.
- [ ] Verify built-in panel resolution and brightness adjustment.
- [ ] Verify actual WDDM rendering, presentation and device recovery.
- [ ] Verify external video and external display audio.
- [ ] Verify Wi-Fi association and transfer independently on each supported band.
- [ ] Verify Bluetooth HID and headset pairing and reconnection.
- [ ] Verify audio through headphones, microphones and protected internal speaker paths separately.
- [ ] Verify camera capture and its privacy indicator.
- [ ] Verify battery gauge and charging on MagSafe and USB-C.
- [ ] Verify lid events, wake, and device recovery after repeated sleep cycles.
- [ ] Verify storage data integrity after physical resume.
- [ ] Verify biometric device binding, enrollment and matching on the real hardware.

## Applications and Apple interoperability

- [ ] Run ARM64, x86 and x64 versions of the same test workload in native Windows.
- [ ] Verify a built ARM64EC host can load an x64 plug-in through the Windows path.
- [ ] Establish and test a separate macOS ABI contract for any Rosetta integration.
- [ ] Transfer data both ways with an Apple peer using its native AirDrop UI.
- [ ] Mirror the Windows desktop onto iPad.
- [ ] Extend the Windows desktop onto iPad and recover layout on disconnect.
- [ ] Mirror iPad to Windows using the native iPad Screen Mirroring control.
- [ ] Verify Universal Clipboard text and image transfers in both directions.
- [ ] Verify Handoff and Universal Control independently.
- [ ] Verify Continuity Camera and Instant Hotspot independently.

For the Windows evidence fields see [processor information](https://learn.microsoft.com/en-us/windows/win32/cimwin32prov/win32-processor) and [storage volume information](https://learn.microsoft.com/en-us/powershell/module/storage/get-volume).
