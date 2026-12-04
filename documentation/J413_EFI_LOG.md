# Persistent J413 EFI phase diagnostics

The Windows Setup selector captures a bounded ASCII diagnostic buffer in the guest EFI driver. At application-level checkpoints it saves the buffer to `\m1n1\j413uefi.log` on an internal NVMe filesystem that contains the existing `\m1n1\boot.bin` anchor. A USB-backed copy takes precedence when its optional log file exists. A read-only block device is skipped. The target is the existing internal FAT ESP, not an APFS macOS filesystem.

The file uses a fixed 16,384-byte write with zero padding. It is the latest phase snapshot, overwritten across attempts, with no unbounded append/history. The logger checks position, write status, short writes and flush, and closes all file/volume handles. Saving does not change Setup selection or security policy. The boot continues if logging fails; the console reports the save error. A successful file flush is required before the console claims the log was saved.

Recorded phases include controller connection completion, presence/status of the USB DART readiness protocol and controller mask, readable filesystem count, the first missing Setup prerequisite on each examined volume, and final option-selection status. This is a **phase log**, not complete UART/DXE/kernel output. It begins when BDS invokes the selector; a failure before that point or before internal writable storage is available cannot be persisted by this mechanism. A power failure or failed underlying NVMe write may leave a partial previous/current snapshot; persistence requires a hardware attempt to qualify.

After installing the current candidate and attempting boot, return to macOS and run:

```sh
sudo ./scripts/read-efi-log.sh --disk disk0s4
```

The command opens `/dev/rdisk0s4` **read only**, parses the FAT32 partition and reports the bootstrap, loader and UEFI files independently. It does not mount, format or modify the partition. FAT geometry, active FAT, cluster ranges, directory traversal bounds, cycles and file size are checked. It also supports an existing FAT32 partition image through `python3 tools/read_efi_log.py image.img`. The short 8.3 filename intentionally avoids depending on long-filename reconstruction.

The copied macOS text file is `.local/efi-logs/latest.log` in the repository. No EFI log exists until the new candidate has reached a saving checkpoint on hardware; an older installed candidate will not produce one. Keep logs private since device paths/status can be machine-specific. Exact build/qualification evidence is recorded in EXP-20261011-J413-025.

The EXP-20261012-J413-026 candidate also prints console-only `UEFI TRACE` markers around TPM confirmation, AfterConsole return, priority boot entry, Setup protocol lookup, and controller connection entry/return. These markers deliberately perform no disk write before connecting controllers: early storage writes could themselves obscure the hang. A stationary final marker narrows the entered operation but is not by itself an exception or proof of a specific hardware driver failure. The persistent phase log still requires connection completion and writable internal storage.

EXP-20261012-J413-027 narrows a confirmed stationary ConnectAll entry marker with `UEFI CONNECT` console output around initial/final default console connection, each recursive controller connection (index, handle and device path), and DXE dispatch. The J413 helper preserves the pinned UefiBootManagerLib connection algorithm and Intel BSD-2-Clause-Patent attribution, checking enumeration failure before using the handle list. It does not bypass a driver or interrupt a running driver Start function. A last controller path identifies the outer recursive connection; the failing child driver still needs owning-layer investigation.

## Current Setup connection policy (EXP-20261012-J413-028)

The Setup selector now connects only non-discoverable xHCI roots registered by the J413 USB bring-up driver, which registers USB1 only after checked DART/core initialization. It uses standard recursive `ConnectController` so the bridge, host, bus and storage descendants still bind normally. It does not call global ConnectAll, reconnect default consoles or run a global DXE dispatch loop. Existing readable filesystems are scanned as before and actual USB connection status is logged even on failure. The EXP-026/027 describe the earlier global connection strategy. Internal NVMe is not forcibly connected for logging; if its writable anchored filesystem is absent, persistence remains unavailable. This removes an unnecessary global dependency from external Setup boot; physical resolution of the reported hang remains unverified.

Contract: [UEFI ConnectController, recursive child connection](https://uefi.org/specs/UEFI/2.10/07_Services_Boot_Services.html#efi-boot-services-connectcontroller). Source: pinned NonDiscoverableDeviceRegistrationLib and AppleUsbTypeCBringupDxe. No unrelated storage driver, security check or Setup prerequisite is bypassed.

## USB checkpoint file

The USB diagnostic build first looks for an existing `J413Setup/J413USB.LOG`
on a writable USB-backed filesystem. The file must be exactly 16 KiB and is
overwritten with the current phase snapshot. The firmware never creates the
USB log file. If there is no eligible file, it can still use the anchored
internal ESP described above. If USB fails before publishing a Simple File
System handle, use the last visible firmware line.

The check uses the same USB I/O ancestry rule as the Setup selector. The
current firmware profile registers only controller USB1. On macOS, `ioreg -p
IOUSB -w0` can show whether the SSD is under `AppleT8112USBXHCI@01000000`
(USB1). macOS seeing the disk under USB1 does not establish UEFI enumeration.


## m1n1 logs before UEFI

Asahi's Recovery-enrolled m1n1 first reads the internal
`m1n1/boot.bin`. The fork's own bootstrap and autonomous loader are two
separate m1n1 programs inside that file. Each now captures its console from
startup, including the m1n1 banner, and can save to its own preallocated 4 KiB
file on the internal ESP. An overlong record keeps the first 768 bytes and the
latest available output, with an omission marker between them.

| File | First saved checkpoint | Final checkpoint if reached |
| --- | --- | --- |
| `m1n1/J413M0.LOG` | Bootstrap finishes platform initialization | Chainload prepared, or the no-proxy stop line |
| `m1n1/J413M1.LOG` | Autonomous loader finishes platform initialization | Immediately before `hv_init()`, or an earlier no-proxy stop |
| `m1n1/J413UEFI.LOG` | Mu's BDS selector starts discovery | Last EFI snapshot that flushed successfully |
| `J413Setup/J413USB.LOG` on the SanDisk | Mu can open the existing file through USB Simple File System | Last EFI snapshot that flushed successfully |

The earliest possible disk save is after platform initialization and NVMe
readiness. A hang in stock Asahi m1n1, before either forked program starts,
cannot be captured by the fork. The logger also cannot record a hang before
its first successful flush or keep writing after storage ownership transfers
to the hypervisor. The platform counter in a valid record orders checkpoints
within an attempt. Because the slots are reused, a later stage that was never
reached can retain old output. An absent file, a preallocated empty record, and
a CRC error are reported separately. [Asahi m1n1 guide](https://asahilinux.org/docs/sw/m1n1-user-guide/) and [open OS boot stages](https://asahilinux.org/docs/platform/open-os-interop/).

The opt-in profile pins the target GPT partition UUID in both binaries and
records it in the build manifest's hashed `TOOLCHAINS.json`. On J413, the
logger verifies the GPT header and array checksums, ESP type and bounds, 4 KiB
sectors and clusters, matching FAT entries, clean FAT flags, the 8.3 filename
and the existing role-specific CRC. Each flush updates one file data sector.
The firmware does not create files or write GPT, FAT, directory or APFS data.

Build and dry-run from the repository on macOS, using the live ESP partition
identifier. The USB-discovery installer creates the two receiver files during
an opt-in installation, once the exact ESP is mounted and the current boot
payload is backed up.

```sh
esp_partition_uuid=$(diskutil info -plist disk0s4 | plutil -extract DiskUUID raw -)
J413_EARLY_LOG_ESP="$esp_partition_uuid" ./scripts/build-j413-boot-experiment.sh
image_sha=$(shasum -a 256 dist/j413/boot-experiment/boot.bin | cut -d ' ' -f 1)
python3 scripts/install-j413-usb-discovery.py --dry-run --esp-uuid "$esp_partition_uuid" --image-sha256 "$image_sha"
```

From the repository, run `sudo ./scripts/read-efi-log.sh --disk disk0s4`
after the physical attempt. The read-only collector needs no mounted volume
and writes the report to `.local/efi-logs/latest.log`. The stock stage, the
last m1n1 checkpoint, and Mu's USB/EFI checkpoint are distinct sources of
evidence. For the 4 December attempt, macOS verified an ARM64 fallback EFI on
the Setup media, and the internal ESP snapshot had a dirty flag and contained
none of the three logs. That leaves open whether the USB Block I/O, FAT mount,
or EFI selection failed. See `EXP-20261204-J413-073` and
`EXP-20261204-J413-074` in the experiment ledger.


## USB1 failure photographed after the early-log build

The xHCI controller published its host protocol and UsbBusDxe bound to it.
The BAR address in the photo matches USB1. Both root-port reads returned
`0x000002a0`, with the Current Connect Status and Port Enabled bits clear.
The PHY signal value matched the existing forced USB2 host profile, and DWC3
reported host mode. At that point the host had not detected a device at
either of its root ports. The on-screen `0 BOOTAA64.EFI candidates` message
reports a later outcome of the discovery chain.

The fork's m1n1 USB setup selects the PIPE handler's dummy backend. Mu
resets DWC3 and sets its host mode, and relies on the inherited PHY state.
The Linux Apple DWC3 glue describes a transition through Type‑C role and
orientation, PHY power-up and selection of the native USB3 PIPE path before
host access. The live ports, power/role and PIPE state need to be distinguished
before changing the order or guessing register values. The photograph alone
does not isolate VBUS, role negotiation, USB2 PHY, SuperSpeed mux/orientation,
or initialization timing.

The revised diagnostic records the count of buses bound, readable root ports
and ports currently connected at the end of the screen. It quiets the periodic
empty-candidate output and takes a final scan when the existing deadline
fires. It does not change the host programming or extend the timed wait.

[Linux Apple DWC3 role and PHY source](https://github.com/torvalds/linux/blob/master/drivers/usb/dwc3/dwc3-apple.c) · [Asahi m1n1 USB setup](https://github.com/AsahiLinux/m1n1/blob/main/src/usb.c)

### Type-C evidence from m1n1 (EXP-077)

The live J413 Apple Device Tree reports `hpm1` as CD3217 under `i2c0` and
`usb-drd1` as a separate controller. macOS attached the SanDisk to the
SuperSpeed child of `usb-drd1`. In the opt-in m1n1 diagnostic build, two
read-only SMBus requests query CD3217 connector and data status just after
its normal power-up. The logger keeps a missing read distinct from a valid
zero value. It also samples the initial and final USB1 PIPE selection on the
same address range used by the existing driver, after checking that the
published range covers the register. No mode, power, reset, or IRQ programming
was added. The autonomous loader prints the cached values at its handoff so
the internal m1n1 log can retain them even if USB never publishes a filesystem.

Compare the two layers when reading a physical result. If the connector says
attached with host and USB3 but neither xHCI port detects a device, examine the
inherited PHY and native PIPE path first. A disconnected or unavailable
connector sample points to earlier Type-C state or I²C visibility instead.
A real boot is required to obtain either result.

[Linux CD321x/TPS driver](https://github.com/torvalds/linux/blob/master/drivers/usb/typec/tipd/core.c) · [TI USB-C status and roles](https://www.ti.com/lit/an/slva843a/slva843a.pdf)

### Physical readback and connector timing (EXP-078)

The submitted capture contains both persisted m1n1 slots. The early sample
shows CD3217 reporting detached and VBUS code zero, with PIPE selection 0x22
before and after setup. The old loader record stops at its configured
pre-hypervisor checkpoint. Its absence of further markers does not
establish a hang at that instruction, and the EFI record is absent.
The new diagnostic reads the same CD3217 again immediately before that
checkpoint, using the recorded device path and existing bounded SMBus
transactions. It labels early and late values independently and reports
an unavailable sample separately from a valid detached value. The diagnostic
issues no CD3217 power or role command at the second sample.

### Controller timeout and short report (EXP-079)

The J413 no-proxy loader now checks command availability before issuing an
existing CD3217/TPS6598x command. It bounds the completion polling to one
second using the platform timer and propagates an unsuccessful SSPS request.
The same sequence and values are used on successful hardware responses.
This covers a reproduced fault path in the command executor. The USB1
physical captures do not establish that this path caused the detached SSD.
[Linux tipd command timeout and busy handling](https://linux.googlesource.com/linux/kernel/git/torvalds/linux.git/+/1c915d6007fab5b87a8c2516dfd37dd614875f9c/drivers/usb/typec/tipd/core.c)

Use `sudo ./scripts/read-efi-log.sh --disk disk0s4 --summary` for the saved
stage checkpoints, USB1 samples and EFI selection results. The full copied
report is still saved under `.local/efi-logs/latest.log`. To summarize that
copy without another privileged raw read, use
`python3 tools/read_efi_log.py .local/efi-logs/latest.log --from-report --summary`.


### Matching a saved log to a built image (EXP-081)

The short report now retains the bootstrap compressed and inner sizes and the
loader's manifest line. Compare both with the candidate or recovery image
when an older payload may still be installed. Size matches are diagnostic
fingerprints. A verified file SHA-256 remains the exact identity proof.
The recorded attempt reported outer compressed size 0x12964c, matching the
EXP-077 build among the three local candidates. The EXP-078 and EXP-079
builds both report 0x129730. The second Type-C sample was introduced in
EXP-078. Record the actual installed hash when attributing a new boot.


### Attachment observed before hypervisor init (EXP-082)

The new report followed the verified EXP-079 installation. Both m1n1 records
were saved. In the autonomous loader, the early connector/data values were
`0x10000000` and `0`. The pre-hypervisor values were `0x100240ff` and
`0x80000073`. CD3217 reported attachment, flipped orientation, host/source
roles and USB2/USB3 indications at the second sample. Those are controller
status flags. The diagnostic `VBUS-code=0` is a decoded field, not an
independent voltage measurement.

The PIPE selection was `0x22` at the two points around the earlier m1n1 PHY
setup. This confirms the existing dummy-path selection at that point, and
does not measure the mux after Mu takes control. CD3217 and xHCI report
different stages of link bring-up. The internal EFI phase log was absent,
and the USB phase file was still empty when read in macOS. The saved loader
checkpoint precedes `hv_init()`; it cannot establish where the new attempt
stopped. Match the UEFI failure screen's root-port and filesystem counts
to this build before deciding whether to change PHY or controller behavior.

[Linux TPS status definitions](https://github.com/torvalds/linux/blob/master/drivers/usb/typec/tipd/tps6598x.h) · [Linux DWC3/PIPE sequencing](https://github.com/torvalds/linux/blob/master/drivers/usb/dwc3/dwc3-apple.c)


### Timed UEFI boot menu (EXP-083)

The J413 BDS menu displays numbered USB media whose standard ARM64
`\EFI\BOOT\BOOTAA64.EFI` application can be opened. It shows the
configured internal Windows Setup option separately and reports whether its
EFI file is visible. Press a number to prioritize a USB entry, **I** to
probe and try the internal option, **R** to rescan or **Enter** for Auto.
Auto rechecks USB at the 30-second deadline and tries it first. The existing
targeted internal NVMe probe follows if USB is exhausted. The timer starts
when the menu is displayed and runs even if the input protocol is absent.

The internal option follows the configured GPT target. The current image
does not search APFS for macOS or bind other internal partitions to build an
unrestricted file browser. The synchronous internal NVMe probe is deferred
until needed. It runs outside the menu's input timer. Normal UEFI image
validation continues to own the boot.

[UEFI event and timer services](https://uefi.org/specs/UEFI/2.10/07_Services_Boot_Services.html)
