# Windows port research for MacBook Air M2 (J413)

The [catalog](README.md) contains one sheet per discovered system component.
It records bundle manifests, IOKit matches, dependencies, active kernel IDs
and fileset identities from Mac14,2 on build 26C5056a. Membership and service
class names are evidence of packaging and possible presence. Runtime ownership
requires a provider path and a resource match. Alternate Silicon families
share classes and can be present in the same system image.

The scan includes nested bundles in `/System/Library/Extensions`,
`/System/KernelKit` and `/System/Library/ExtensionKit`, plus system DriverKit,
SystemExtensions and filesystem roots. Metadata-only definitions are
cataloged with their own type. The three paths without a readable manifest
remain listed for research. There are 349 kernel fileset identities and 250
loaded identities. Of 1,265 sheets, 677 remain in the unclassified group.
The priority of the other sheets is a first-pass grouping, with hardware
relevance still to be verified case by case.

The public catalog includes only system component evidence. Full private
capture metadata stays in the local workspace. No Apple executable is
redistributed. The separate [Rosetta inventory](ROSETTA.md) covers x86Support,
translation services and the Windows emulation boundary.

## P0 — external Setup, storage and platform resources

- **USB-C and storage.** The earlier J413 path builds the ARM64 selector around
  USB enumeration before synchronous internal NVMe binding. Confirm xHCI
  parent, USB device path, Block I/O child, SimpleFS child and the exact
  `EFI/BOOT/BOOTAA64.EFI` image separately. After handoff, Windows inbox USBXHCI,
  USBHUB3, mass-storage and HID own the respective protocols if ACPI and
  controller state satisfy their contracts. The WDK FX2 projects are USB
  clients. The UCSI samples require a UCSI transport. None provides J413
  Apple PHY, DART or USB controller initialization.
- **Internal storage.** IONVMeFamily is present and loaded. ANS/NVMe is a
  distinct risk from APFS. The existing project uses an NVMe bridge, whereas
  the Linux Apple NVMe implementation owns physical queues and coprocessor
  resources. Confirm boot reads and reset behavior with the existing bridge
  before attempting a native Storport replacement. APFS access does not
  address the NVMe bind stall.
- **Platform.** Verify T8112 ACPI resources against the [J413 device
  tree](https://github.com/AsahiLinux/linux/blob/asahi/arch/arm64/boot/dts/apple/t8112-j413.dts)
  and the repo's [DSDT](../../../platforms/j413/mu/Platform/MacBookAirM2Pkg/AcpiTables/DSDT.asl).
  Establish which layer programs DART, PCIe and USB power and what survives
  ExitBootServices. Generic Windows SPB or GPIO examples can define client
  integration after publishing the bus resources. They provide no T8112
  register protocol. Next checkpoint is the USB ARM64 Setup loader and a
  readable Setup volume. Preserve the previous ESP file and test with the
  recorded installer workflow when hardware access is available.

## P1 — keyboard, trackpad, display, GPU and runtime transport

- **Built-in input.** AppleDockChannel and AppleHIDTransportFIFO are loaded.
  Follow the chain from the J413 ACPI `APPL0008` resource through MTP and
  RTKit, FIFO framing, interface discovery, descriptors and reports. The repo
  already has bounded FIFO, stream, command, firmware and discovery cores.
  Its KMDF wrapper still needs a qualified MTP startup, IRQ/DART adapter
  and discovery-driven VHF publication. Validate a single real keyboard
  report and its descriptor before switching to Precision Touchpad contact
  reporting. The [existing protocol research](../DOCKCHANNEL.md) records
  the evidence chain and portable implementation.
- **Display and GPU.** AppleDCP, AppleDCPDPTXProxy, AGXG14G and the G14G firmware
  bundle are loaded. DCP owns scanout and display management. G14G firmware and
  the WDDM KMD/UMD own rendering, GPU virtual memory, queues, fences and reset.
  KMDOD is useful for a display-only reference. The DSDT `APPL0002` ID does
  not establish AGX admission for this variant. First qualify scanout, then
  one native G14G submit and fence, then present and recovery. Retain the
  firmware framebuffer recovery route.
- **Transport.** Match RTBuddy endpoints and firmware ABI to each service.
  The generic mailbox, memory translation, interrupt and power contracts
  precede client work. RTBuddy and RTBuddyV3 are present, but this capture
  marks only RTBuddy loaded. Treat the distinction as version-specific.

## P2 — filesystems, network, power and sound

- **APFS.** Both APFS runtime and filesystem bundle metadata are present.
  Stage A opens a raw image in userspace, lists volumes, and extracts a
  specified regular file. A Windows mount would require a filesystem
  implementation, Windows namespace and I/O handling, and tests for
  checkpoint selection, object maps, extents, compression and corrupt images.
  FastFAT/CDFS are filesystem architecture references. Minifilters filter
  I/O for an existing filesystem. This pass adds [APFS image access](#apfs-image-access).
- **Network.** The live loaded WLAN IDs include AppleBCMWLANCore and
  AppleBCMWLANBusInterfacePCIe. The Mac-suffixed variants were present but
  inactive. Record the attached PCIe device, firmware and DMA ownership
  before implementing WiFiCx. NetAdapterCx and NDIS guide the adapter layer.
  Bluetooth requires its own HCI transport and firmware. Centauri entries
  include IOSkywalk dependencies, which are evidence of a declared interface
  and insufficient to identify a supported device on this board.
- **Power.** T8112PMGR, AppleSMC, clocks, battery and thermal telemetry have
  different roles. Resource and power-state ownership belongs to the platform
  and ACPI interfaces. Confirm battery and thermal reads before transitions.
  A power or battery simulator sample demonstrates an OS contract only.
- **Audio.** AppleAOPAudio is live. Qualify RTKit and DMA, then the analog and
  digital routes through AOP/MCA/codec. Use SysVAD/ACX for Windows interfaces.
  Microphone and headphone paths are separate checkpoints. Speakers require
  matched amp limits and protection across restart and error paths.

## P3 and P4 — media, accessories and OS internals

- ISP/camera work needs the firmware queue and capture pipeline before
  AVStream integration. Video decoder, encoder and Neural Engine have
  separate firmware and user-mode contracts. USB4, external DP and display
  brightness need distinct link, power and display tests.
- The XboxGamepad DriverKit bundle and USB HID are separate from internal
  DockChannel. Verify Windows inbox controller support on the actual bus and
  device. Touch ID's ExtensionKit settings UI and SEP authentication are
  separate components. The [SEP and Mesa analysis](../coprocessors/AppleSEPManager.kext.md)
  follows the live providers and both m1n1 boot paths to the Windows biometric
  interface. The [Rosetta and Prism analysis](ROSETTA.md) follows CPU translation
  and application ABIs as a separate software stack.
- KernelKit Libm and pthread provide kernel runtime facilities. ExtensionKit
  `.appex` and `.appexpt` entries describe hosted extensions or extension
  points. A Windows equivalent would be an OS or application function,
  and usually requires no hardware driver.
- Inactive Intel and alternate Apple SoC variants remain indexed. Unnamed or
  uncertain records retain paths and dependencies. Prioritize them when a
  live provider, resource or public implementation links them to J413.

[Asahi M2 hardware support and upstream inventory](https://asahilinux.org/docs/platform/feature-support/m2/)
[Microsoft VHF](https://learn.microsoft.com/en-us/windows-hardware/drivers/hid/virtual-hid-framework--vhf-) · [WDDM](https://learn.microsoft.com/en-us/windows-hardware/drivers/display/windows-vista-and-later-display-driver-model-architecture) · [File system drivers](https://learn.microsoft.com/en-us/windows-hardware/drivers/ifs/about-file-system-drivers)

## Aurora WDK samples

Audited Aurora `main` at `34c8e967f0fc9bac4febbad50e1999d0d8f5923f` and
`apple-serial-winpe` at `ba15bc1f4f8502857dc7bbac23162be91270087f`.
Each contains 273 Visual Studio C++ projects, with 257 explicitly declaring
an ARM64 configuration. The counts include helper apps and libraries.
An ARM64 configuration does not establish successful compilation or
compatibility with an Apple hardware ID.

The Aurora-specific serial commit modifies two files. `pnp.c` accepts a
memory aperture covering at least the serial register span instead of
requiring an exact length. `AURORA_QEMU_PCI_SERIAL` guards debugger-port
arbitration. `serlog.h` provides event constants for the verification build.
The J413 DSDT exposes `APPL8900` as a Samsung-style UART and `APPL0008` as
the input transport. The branch does not implement either protocol.
WinPE disk-backed logging in the repo can be pursued independently.

Other useful references include `hid/vhidmini2` for HID modeling,
`spb/SkeletonI2C` for controller framework structure, `video/KMDOD` for
display-only behavior, `filesys/fastfat` for filesystem structure and
`network/wlan/wificx` for Wi-Fi interfaces. The audio, camera, storage, power,
GPIO, thermal, Bluetooth and USB projects were included in the project
index. Their sample hardware contracts must be reviewed before any port.

[Audited Aurora main](https://github.com/aurora-silicon/Windows-driver-samples/tree/34c8e967f0fc9bac4febbad50e1999d0d8f5923f)
[Aurora serial-only commit](https://github.com/aurora-silicon/Windows-driver-samples/commit/ba15bc1f4f8502857dc7bbac23162be91270087f)

## APFS image access

For a regular, raw single-container image beginning at the APFS partition
rather than a whole GPT disk, use a Python environment with the matching
libfsapfs bindings. The image reader opens the image for reading, checks
container bounds, and delegates filesystem interpretation to libfsapfs.
Extraction writes one explicitly named output file and refuses to overwrite
an existing destination.

```text
python -m pip install libfsapfs-python==20261030
python tools/apfs_image.py container.img info
python tools/apfs_image.py container.img extract 0 /docs/example.txt example.txt
```

A whole raw GPT image can also be read directly. Select the numbered APFS
partition and use the source logical sector size (512 by default).

```text
python tools/apfs_image.py --partition 2 --sector-size 4096 disk.img info
python tools/apfs_image.py --partition 2 --sector-size 4096 disk.img extract 0 /docs/example.txt example.txt
```

The primary GPT header and entry-array checksums, APFS type GUID, and usable
LBA bounds must pass before the backend sees a partition. The view limits
reads to the selected extent. [UEFI GPT format](https://uefi.org/specs/UEFI/2.10/05_GUID_Partition_Table_Format.html)

Volume listing and checked extraction passed on an unencrypted APFS image
created by macOS. A CPython 3.12 Windows ARM64 wheel exists, and its extension
module was checked for the ARM64 PE machine value. Execution on Windows,
mounted APFS volumes, encrypted data and kernel integration remain
unqualified. The tool does not request key material.

[Apple File System format specification](https://developer.apple.com/support/downloads/Apple-File-System-Reference.pdf) · [libfsapfs](https://github.com/libyal/libfsapfs) · [Python packages](https://pypi.org/project/libfsapfs-python/20261030/)

## Reproduce

```sh
mkdir -p .local
python3 tools/macos_driver_inventory.py .local/driver-inventory.json
python3 tools/render_macos_driver_catalog.py .local/driver-inventory.json .local/catalog-j413
python3 tools/wdk_sample_inventory.py /path/to/Windows-driver-samples --ref HEAD
python3 tools/wdk_sample_inventory.py /path/to/Windows-driver-samples --ref apple-serial-winpe
```

Each of the first two commands takes a fresh output path. The catalog is
metadata-level coverage of the measured system. Notes on internal callbacks
and firmware must be added using source-level or runtime evidence. Current
M2 driver packages remain subject to the existing repository admission gates.
