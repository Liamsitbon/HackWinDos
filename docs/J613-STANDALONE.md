# J613 standalone boot (no Hackintosh)

Status 2026-11-29: implemented in m1n1 and host-tested. **Off by default.** It has
not run on hardware yet.

## What it is

Today the Air's ESP `m1n1/boot.bin` fails its preflight on J613. It then prints
"Running proxy..." and the Hackintosh runs `run_uefi.py`. This change gives
boot.bin a J613 runtime (`m1n1_windows/src/hv_autonomous_runtime_j613.c`) that
does the same work as `run_uefi.py` and proxyclient `HV`, in C, and enters Mu
without a host.

The gate is one file on the stub ESP: `m1n1/j613-standalone.conf`. The example
is `config/j613-standalone.conf.example`. boot.bin enters Windows by itself only
when that file exists, parses, and says `standalone=on`. In every other case it
falls back to "Running proxy..." exactly as today:

- the file is missing
- the file has a bad line
- the file says `standalone=off`

## Boot flow (boot.bin with a J613 manifest, layout id 0x613)

1. `hv_autonomous_boot_if_present` runs the 3 s USB debug-host window. If a host
   attaches, the proxy takes over (the assisted workflow, unchanged).
2. `hv_autonomous_prepare` sees chip T8122 and calls `hv_autonomous_prepare_j613`.
   The J313 path is untouched.
3. The VALIDATE stage:
   1. Checks layout 0x613 and the chip.
   2. Checks the heap is below the guest.
   3. Runs `nvme_init`.
   4. Reads the switches (`rust_esp_read_file`, first ESP that has the file).
   5. Loads the trackpad firmware.
   6. Picks the vUART target.
   7. Checks the RAM bounds.
   8. Builds the J613 launch-contract golden and preflights PRE_HV_INIT.
   
   Any failure here runs `nvme_shutdown` and goes to the proxy fallback.
4. PLATFORM → DECOMPRESS (xz Mu FD, CRC) → BOOT_DATA → STAGE2 → PCI_NVME →
   XHCI → VUART (POST_HV_INIT) → READY (switches, POST_MAPS) → ENTERED
   (PRE_GUEST, `hv_start`).

## run_uefi.py step → C function → status

Status values:
- **ported**: the step is in C.
- **tested**: covered by host tests.
- **missing**: not in C.

| run_uefi.py / proxyclient step | C (m1n1_windows/src) | status |
|---|---|---|
| Board/layout pin (`--phys-base`, predicted guest base) | `J613_AUTONOMOUS_LAYOUT` (generated from `config/j613-guest-layout.json`), `hv_assisted_layout_compute` in `prepare_boot_data` | ported, tested (layout generator `--check`, golden test) |
| Launch descriptor / `capture_contract` at 4 checkpoints | `hv_launch_golden_j613_init`, `HV_J613_STANDALONE_*_SCHEMA`, `check_checkpoint` | ported, tested (`hv_launch_golden_j613_test`) |
| `--allow-unsupported-cpufreq` | PLATFORM stage: a `cpufreq_init` failure is logged and is not fatal | ported |
| `--no-guest-gxf` | `enter_guest`: no SPRR/GXF set-up | ported |
| `firmware/*` switch files (`j613 mtp/screen/usb/battery/kbdlight`) | `hv_j613_config_parse` on `m1n1/j613-standalone.conf`, `read_switches` | ported, tested (`hv_j613_config_test`, `tests/test_j613_standalone_config.py`) |
| `HV.load_raw`: copy ADT, TrustCache, SEPFW, preoslog, Mu; boot args; RVBARs | `prepare_boot_data`, `prepare_secondary_rvbars` | ported |
| `HV.load_raw`: `/chosen/memory-map` (SEPFW, TrustCache, DeviceTree, BootArgs, preoslog, Kernel-mach_header) | `hv_j613_edit_guest_adt` (`hv_j613_plan.c`) on `hv_adt_edit.c` | ported, tested byte-for-byte vs proxyclient (`tests/test_j613_standalone_adt.py`) |
| `HV.load_raw`: drop `__OS_LOG` segments under /arm-io | `hv_adt_edit_remove_segment` | ported, tested |
| `HV.setup_adt`: delete the USB debug-port nodes, product strings | `hv_j613_edit_guest_adt` | ported, tested |
| `j613 mtp off` → `/chosen wom-avhd-off` | `hv_j613_edit_guest_adt` (`hide_avhd`) | ported, tested |
| ADT window check (`align(devtree_size)`) | capacity-checked edits; growing edits last; tail zeroed | ported, tested |
| MCC TrustZone carveout unmap (m1n1 90dbf4c) | `hv_j613_plan_ram_maps` from `mcc_carveouts` | ported, tested |
| `hv.init()`, guest RAM, /arm-io pass-through | `map_stage2`: `hv_init`, `hv_prepare_guest_cpu_state`, `hv_map_hw` | ported |
| `--low-mem` `map_hw` | `map_stage2` | ported |
| PCI ECAM + NVMe (`hv_pci_init`) | PCI_NVME stage | ported (existing function) |
| `XHCI-C-HOOK` ordering (0xb02280000) | `hv_vgic_rearm_j313_xhci_trace` | ported (existing function) |
| vUART | `map_vuart`. With a host bound it uses USB; otherwise the physical UART, which nobody reads on the Air | ported |
| `tba.video` | boot args in `prepare_boot_data` | ported |
| Framebuffer validation against RAM, firmware and ramdisk | `hv_j613_layout_regions`, golden regions | ported, tested |
| `HV.start`: `fb_improve_logo`, `fb_shutdown(True)` | `apply_switches` | ported |
| `configure_display_consumers`: clear the FB, stream to the host, `j613 screen on` panel mirror | `apply_switches` (`hv_configure_fb_stream`, `hv_configure_fb_mirror`) | ported. Without a host the panel mirror is the only display |
| Trackpad firmware (`firmware/tpmtfw-j613.bin`) | `load_trackpad_firmware`: `m1n1/tpmtfw-j613.bin`, else `vendorfw/firmware.cpio`; HIDF check; `hv_dchid_set_mt_firmware` | ported, tested (cpio/HIDF) |
| `j613 usb reset` | `hv_usb_ordered_reset` | ported |
| `j613 battery on` | `hv_battery_set_mode` | ported |
| `j613 kbdlight on N` | `hv_kbdlight_setup` | ported |
| `--ramdisk` | not loaded; its window is kept free (Windows boots from the SSD) | not needed |
| `j613 clock` → `/chosen wom-wall-clock` (host clock, `tools/j613/guest_clock.py`) | `hv_j613_wall_clock_apply` (`hv_j613_rtc_hw.c`: SMC `CLKM` + PMU `rtc_offset` over SPMI) on `hv_j613_rtc.c`; `clock=`, `tz=`, `utc_offset_minutes=` | ported, tested (`hv_j613_rtc_test`, `tests/test_j613_standalone_config.py` vs guest_clock.py and the tz database, `tests/test_j613_standalone_adt.py` byte-for-byte vs run_uefi.py). See [Wall clock](#wall-clock) |
| Built-in Wi-Fi (`j613 wifi …`) | — | **missing**: another agent's area; it would also need the Wi-Fi firmware and the network on the ESP |
| `HV.map_essential` PMGR/other tracers; `HV.start` disabling the other iodevs | — | **missing**: pass-through, as on J313 standalone |
| `--wdt-cpu` | — | not ported (opt-in, off in assisted mode too) |
| Host-only: hv.log, browser FB viewer, telemetry, SIGINT snapshot, `hv.run_shell` | — | assisted only (no host) |

## Wall clock

Assisted mode hands Mu the Hackintosh's local time (`run_uefi.py`, `j613 clock`). The
standalone runtime reads the Air's own RTC instead and sets the same ADT property,
`/chosen wom-wall-clock` = `struct.pack("<QQ", local seconds since 1970, CNTPCT)`, as the
last guest ADT edit in BOOT_DATA. Mu's `VirtualRealTimeClockLib` is unchanged.

How the RTC is read (the Asahi Linux way):
- `drivers/rtc/rtc-macsmc.c` `macsmc_rtc_get_time()`: UTC seconds =
  `sign_extend64(CLKM + rtc_offset, 47) >> 15`. `CLKM` is a 6-byte SMC key (a 48-bit
  counter at 32768 Hz). `rtc_offset` is a 6-byte NVMEM cell in the primary PMU.
- SMC: 6 bytes do not fit the reply, so they come from the SMC's shared SRAM buffer
  (`smc_read_exact`, as `drivers/mfd/macsmc.c` `apple_smc_rw_locked()`; the reply size
  must be 6, as rtc-macsmc checks).
- PMU: `drivers/nvmem/apple-spmi-nvmem.c` reads the cell over SPMI (Extended Register
  Read Long above 0xff, regmap-spmi). Where the cell is comes from the device trees:
  T8122 (Asahi `t8122.dtsi`) and T8112 (`t8112.dtsi`): SPMI controller `0x2e4714000` /
  `0x23d714000`, PMU (stowe) at address 0xe, `rtc-offset@f900`; T8103 (`t8103.dtsi`):
  `0x23d0d9300`, 0xf, `0xd100`. m1n1 checks this against the ADT: an `/arm-io/nub-spmi*`
  or `spmi*` node with that MMIO base, with a child whose `reg` is the PMU address
  (proxyclient `m1n1/hw/pmu.py`). Read-only: nothing is written to the SMC or the PMU.
- The whole second is paired with the counter value at its start (the 1/32768 s
  fraction is taken off CNTPCT).

Settings in `m1n1/j613-standalone.conf` (strict: a bad value makes the whole file
invalid, so boot.bin falls back to the proxy):

| setting | meaning |
|---|---|
| `clock=on` (default; also `real`) | the RTC, in the zone below |
| `clock=off` | no property: Mu's 2019-01 clock (as `j613 clock off`, the expired-password escape) |
| `clock=YYYY-MM-DD` / `clock=YYYY-MM-DDTHH:MM` | that local start time (12:00 without a time), counting from boot; no RTC read |
| `tz=<POSIX TZ>` | zone for `clock=on`. The last line of a tz database file, for example `CET-1CEST,M3.5.0,M10.5.0/3` (Europe/Berlin, Windows "W. Europe Standard Time"), `EST5EDT,M3.2.0,M11.1.0`, `IST-5:30`. Only `Mm.w.d` rules (no `Jn` / `n`); a summer-time zone must give its rules. Note the POSIX sign: `CET-1` is UTC+1 |
| `utc_offset_minutes=N` | instead of `tz=`: a fixed offset east of UTC, -720..840 (60 = UTC+1), no summer time |

Windows keeps the RTC in local time, so the zone must match the Windows install's zone
(`tools/j613/autoinstall/oobe-unattend.xml`: W. Europe Standard Time; the example conf
sets it). Without `tz=` / `utc_offset_minutes=` the guest gets UTC. Only one of them
may be given.

When the property is left out (Mu then starts at 2019-01, as `j613 clock off`):
- `clock=off`;
- the RTC read fails (no cell for the chip, ADT check, SPMI, SMC);
- the RTC reads before 2020-01-01 or from 2100-01-01 UTC (implausible, as after an RTC
  reset), or the local / fixed time is outside Mu's window [2020, 2100);
- no room in the guest ADT window.

Log lines (physical UART, or the USB console if a host attached in the boot window):

    Standalone J613: clock: CLKM <12 hex> + /arm-io/<bus> <pmu>@0xf900 rtc_offset <12 hex> = <s> s UTC + <n>/32768
    Standalone J613: clock: wom-wall-clock = 2026-12-03 20:15:07 local (UTC+01:00) counter 0x...
    Standalone J613: clock: wom-wall-clock left out (<reason>): Mu starts at 2019-01

Hardware check (not run yet): the first line's UTC time must match macOS's clock; in
Windows, `Get-Date` must show the local time. The SPMI controller base, PMU address and
cell offset for T8122 come from the Asahi device tree, not from this Air's ADT.

## What boot.bin does on hardware

- **Today (installed boot.bin, J313 layout id):** PREFLIGHT FAIL → "Running proxy...".
- **With this build, no conf or `standalone=off`:**
  - The log says "Standalone J613: …".
  - NVMe is initialized and shut down again.
  - Then "Running proxy...".
  
  The Hackintosh workflow is the same as today.
- **With `standalone=on`:** Windows starts without the Hackintosh.
  - The display is the panel mirror (`screen=on`).
  - The trackpad works if its firmware is on the ESP.
  - Windows has no Wi-Fi. The clock comes from the Air's RTC (see [Wall clock](#wall-clock)).
  - There is no hv.log. Guest UART output goes to the physical UART.
  - Once hv_start runs there is no proxy fallback. A hypervisor crash reboots
    the Air, which then runs boot.bin again and may boot-loop.

## What installing it would need (not done; owner's yes first, CLAUDE.md)

Both steps are disk/boot changes on the Air:

1. Build: `BOARD=j613 sh scripts/build-development.sh --display virtual --debug uart`,
   or `j613 build <name>` (m1n1 only). The result is `dist/j613/debug-uart/boot.bin`.
2. Install boot.bin to the stub ESP from macOS on the Air:
   `sudo scripts/install-esp.sh install --disk diskXsY --image boot.bin`.
   This backs up to `/var/backups/m1n1-windows/`, renames atomically, and
   `restore` undoes it. With no conf file this changes nothing visible.
3. Only for the hardware test: copy the example to the same ESP as
   `m1n1/j613-standalone.conf` with `standalone=on`. Optionally add
   `m1n1/tpmtfw-j613.bin`.

## Hardware test (proposal)

1. Install boot.bin without a conf file. Check that the Air still reaches
   "Running proxy..." and that `j613 again` still runs Windows assisted.
2. Write the conf with `standalone=on mtp=off trackpad=off battery=off`. Boot
   with the Hackintosh unplugged. Expected: Windows on the panel.
3. Then `mtp=on`, then `trackpad=on`, one at a time (the same order as the
   SError plan).

Risk and way back:
- A crash after `hv_start` can boot-loop.
- Way back: hold the power button for the boot picker and start macOS. In macOS,
  either delete the conf or set `standalone=off`, or run `install-esp.sh restore`.
- The 3 s USB window still lets the Hackintosh take over when it is plugged in.

## Known issues found on the way (not fixed here)

- `rust/src/adt.rs` accessors ignore their `dt` argument and use the global ADT.
  So the J313 runtime's `adt_setprop(guest_adt, …)` edits the host ADT, not the
  guest copy. J613 uses `hv_adt_edit.c` instead.
- The J313 runtime names "Kernel_mach__header". The real ADT property is
  "Kernel-mach_header" (proxyclient maps `_`→`-`, `--`→`_`).
- `tools/artifact_manifest.py` still describes only the J313 guest contract
  (layout_version 1).
- If a stage after VALIDATE fails, the fallback proxy starts with `hv_init` and
  NVMe already done. This is the same as the J313 runtime.
