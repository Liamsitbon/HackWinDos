# AppleMtpInput: J613 (MacBook Air M3) built-in keyboard and trackpad

`AppleMtpInput.inf` binds to `ACPI\APPL0613`, the AVHD virtual device that m1n1
exposes (m1n1_windows/src/hv_dchid.h, Mu J613 DSDT `Device(AVHD)`).

Needs, on the m1n1 side:

* an m1n1/Mu build with hv_dchid (build 30 or later);
* `firmware/tpmtfw-j613.bin` on the host for the trackpad
  (`python3 tools/j613/extract-tpmtfw.py "/Volumes/EFI - WINDO"`);
  without it only the keyboard comes up.

Install (unsigned test build from CI artifact `AppleMtpInput-J613-ARM64-Debug`):

1. Windows test signing on (`bcdedit /set testsigning on`, reboot).
2. Copy `AppleMtpInput.inf`, `.sys`, `.cat` into `WINSRC:\j613-jobs\drivers\`;
   the startup mailbox runs `pnputil /add-driver *.inf /install`.

Check with `AppleInputDiag.exe`: `KeyboardReportAcceptedCount`,
`TrackpadReportSubmittedCount`, `FragmentFailureCount` (= m1n1 queue drops).
Host side, hv.log should show `dchid: bring-up done` and
`dchid: AVHD device at 0x5300000000, GSIV 65`.

## When the device shows Code 10

Every start writes a record under the devnode's `Device Parameters` key
(`HKLM\SYSTEM\CurrentControlSet\Enum\ACPI\APPL0613\<instance>`) and under
`Services\AppleMtpInput\Parameters`, readable without a debugger
(`reg query ... /s /f Avhd`; `tools/j613/autoinstall/j613-input-state.cmd`
prints it, `scripts/j613-windows-diag.sh` summarises it):

* `AvhdStartReason`: 0 ok, 1 no resources, 2 no memory range, 3 no range is
  the AVHD page, 4 range shorter than 4 KiB, 5 `MmMapIoSpaceEx` failed,
  6 MAGIC is not `AVHD`, 7 VERSION 0 (see `include/apple_input_avhd_start.h`).
* `AvhdStartStatus`: what PrepareHardware returned. Resource problems return
  `0xC0000182` (STATUS_DEVICE_CONFIGURATION_ERROR), a page that is not m1n1's
  returns `0xC0000186` (STATUS_DEVICE_PROTOCOL_ERROR), a failed mapping
  `0xC000009A`.
* `AvhdStartFlags`: what was tolerated (MemoryLarge, page inside a larger
  range, extra descriptors, mismatched list counts, no interrupt = polling at
  8 ms, ...).
* `AvhdRawN*` / `AvhdTransN*`: the first 8 raw and translated descriptors
  (Type word = type | share << 8 | flags << 16; memory: start/length,
  interrupt: vector/level).
* `AvhdTransportStatus`: written in D0 after KMDF connected the interrupt;
  `0xffffffff` means the start stopped between PrepareHardware and D0
  (interrupt connection).

The driver accepts any resource assignment in which one memory range can be
the AVHD page (`AI_AVHD_IPA`); MAGIC/VERSION decide whether it is m1n1's.
