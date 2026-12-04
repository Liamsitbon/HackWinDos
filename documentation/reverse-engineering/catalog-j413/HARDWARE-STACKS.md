# J413 USB and hardware stack evidence

This snapshot comes from Mac14,2, build 26C5056a. It joins the live IOService
topology with the matching Boot Kernel Collection and the project source.
Instance addresses and USB serial numbers are omitted. A symbol below records
a name defined in the image. The candidate Windows ownership comes from the
project and public interfaces.

## USB-C to the external SSD

In IOService, `usb-drd0` and `usb-drd1` each parent an
`AppleT8112USBXHCI` instance. Both instances have a high-speed
`AppleUSB20XHCIARMPort` and a SuperSpeed `AppleUSB30XHCIARMPort` child.
Each corresponding `atc-phy` node has an `AppleT8112TypeCPhy` child. The
`dart-usb0` and `dart-usb1` nodes are separate in the registry; the Asahi
t8112 device tree explicitly links each DWC3 controller to its PHY and two
DART mappings. The macOS binding demonstrates how this unit attaches those
controllers. The project currently qualifies only its existing USB1
firmware handoff path for the next native experiment.

| Role | Apple evidence | Owner to verify in the Windows path |
| --- | --- | --- |
| Type-C link and electrical lane bring-up | `AppleT8112TypeCPhy` service and defined `AppleTypeCPhy::initUSB2`, `sleepUSB2`, `wakeUSB2` | m1n1/firmware platform initialization. USB2 and SuperSpeed require separate observations. A USB2 root-port service says nothing about the SuperSpeed lane orientation. |
| DWC3/xHCI controller and power | `AppleT8112USBXHCI` service and `AppleSynopsysDRDUSBXHCI::start`, `reset`, `updateSystemPowerManagement` in the Synopsys image | m1n1 hands off the supported host role, Mu binds xHCI before the EFI loader runs, and Windows needs its own xHCI/UCX handoff contract. Failure at a role change differs from failure during disk discovery. |
| DMA translation | `dart-usb0`/`dart-usb1` providers, plus `AppleT8110DART::invalidateTLB` in the collection | Verify the selected stream mapping survives while each active owner uses its rings. A valid CPU MMIO address is insufficient evidence of working DMA. |
| Hub and USB interface | `IOUSBHostFamily` and `AppleUSBHub` collection entries | In Mu, xHCI binding is followed by USB I/O interface publication. In Windows, `Usbhub3.sys` enumerates the attached functions once the host controller works. |
| USB disk | `IOUSBMassStorageDriver::BulkOnlySendCBWPacket`, `BulkOnlyTransferData`, `BulkOnlyReceiveCSWPacket` show named stages of the bulk-only transport | In Mu, verify a USB-backed Block I/O and then a filesystem handle. In Windows, interface properties determine whether the standard path uses `Usbstor.sys` or `Uaspstor.sys`. The observed names identify bulk-only methods and give no evidence of how the previously tested SSD negotiated. |
| Boot application | A Simple File System handle with a USB I/O ancestor, then a readable ARM64 EFI application at `\\EFI\\BOOT\\BOOTAA64.EFI` | Mu's selector offers the application; the Windows loader and WinPE then need to find their own boot files. Windows reaching its loader and Windows Setup reading the disk are independent checkpoints. |

Record the first missing stage in this order: DART-ready marker, xHCI
connection, USB I/O, USB-backed Block I/O, Simple File System, EFI selection,
then Windows Setup reading the source media. Capture a time and status for the
last successful stage. If an EFI application returns, the new selector drains
the pending options, rescans once for new USB filesystems, and records
`USB ARM64 rescan after loader return` before trying NVMe.

## Other live devices and binary entry points

| Stack | Observed macOS evidence | Porting boundary |
| --- | --- | --- |
| Keyboard and trackpad | `AppleDockChannel → AppleDockChannelDevice (mtp-transport) → AppleHIDTransportDeviceFIFO → AppleHIDTransportProtocolSCMFIFO → keyboard / multi-touch`. The collection contains `AppleDockChannel::_interruptFilter`, `_interruptAction`, `flushFifos` and `AppleHIDTransportProtocolSCMFIFO::getReportGated`. | The DockChannel FIFO, firmware startup and HID report layers must each work before the Windows HID client can consume input. Capture an interrupt and a complete packet before translating any HID attributes. |
| Graphics | Live `AGXAcceleratorG14G` and firmware-side `AGXFirmwareKextG14RTBuddy`; the G14G image defines `AGX3DChannelSKU::submitBuffer` and `AGX3DWorkQueue::alloc3DChannel`. | WDDM must own submission, residency and completion. Firmware desktop display is insufficient to establish that graphics commands execute. |
| Display | `AppleDCPExpert::start` and `DCPEndpointV2::start` are defined in the DCP image. | The DCP firmware interface and scanout need separate checks from GPU rendering. |
| Internal SSD | Live `AppleANS3CGv2Controller`; IONVMeFamily defines `AppleANS3CGv2Controller::SubmitCommand` and `IONVMeBlockStorageDevice::QueueSubmitRequest`. | The Windows path currently presents synthetic NVMe. Its successful reads would validate the bridge, not a native ANS Windows miniport. |
| Thunderbolt and USB4 | `AppleThunderboltHALType5`, `AppleThunderboltNHIType5`, `AppleThunderboltUSBDownAdapter` and `AppleTypeCRetimer` appear in IOService. | A direct USB disk and a tunneled USB4 dock exercise different setup contracts. Qualify the direct route first. |

[Boot Kernel Collection index](KC-INTERNALS.md) · [Platform and driver research](PLATFORM.md) · [DockChannel research](../DOCKCHANNEL.md)

- [Asahi t8112 device tree](https://github.com/AsahiLinux/linux/blob/asahi/arch/arm64/boot/dts/apple/t8112.dtsi)
- [UEFI USB support](https://uefi.org/specs/UEFI/2.11/17_Protocols_USB_Support.html)
- [Microsoft USB host stack](https://learn.microsoft.com/en-us/windows-hardware/drivers/usbcon/usb-3-0-driver-stack-architecture)
- [Microsoft USB class drivers](https://learn.microsoft.com/en-us/windows-hardware/drivers/usbcon/supported-usb-classes)
- [Apple XNU Mach-O load command layout](https://github.com/apple-oss-distributions/xnu/blob/main/EXTERNAL_HEADERS/mach-o/loader.h)
