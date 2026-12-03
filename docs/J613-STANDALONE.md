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
   A failure in a later stage, once `hv_init` has run, reboots instead
   (see Known issues).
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
| `j613 clock` → `/chosen wom-wall-clock` | — | **missing**: m1n1 has no RTC reader. Asahi's rtc-macsmc needs the SMC counter plus an offset from PMU NVMEM. Without it Mu uses its default time (2019-01) |
| Built-in Wi-Fi (`j613 wifi …`) | — | **missing**: another agent's area; it would also need the Wi-Fi firmware and the network on the ESP |
| `HV.map_essential` PMGR/other tracers; `HV.start` disabling the other iodevs | — | **missing**: pass-through, as on J313 standalone |
| `--wdt-cpu` | — | not ported (opt-in, off in assisted mode too) |
| Host-only: hv.log, browser FB viewer, telemetry, SIGINT snapshot, `hv.run_shell` | — | assisted only (no host) |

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
  - Windows has no Wi-Fi and the clock reads 2019-01.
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

## Known issues found on the way (fixed)

- `rust/src/adt.rs` accessors ignored their `dt` argument and used the global
  ADT, so the J313 runtime's `adt_setprop(guest_adt, …)` edited the host ADT.
  They now work on the tree they are given (host test `adt_rust_test`, two
  distinct ADT blobs). `adt_setprop` still only overwrites a property of the
  same size; J613 keeps `hv_adt_edit.c` because it adds, grows and deletes.
- The J313 runtime named "Kernel_mach__header" (proxyclient's attribute
  spelling). The ADT property is "Kernel-mach_header" (`HV_ADT_PROP_KERNEL_HEADER`,
  host test `hv_guest_memory_map_test`).
- `tools/artifact_manifest.py` described only the J313 guest contract. It now
  has the J613 contract (layout 0x613, `config/j613-guest-layout.json`, checked
  against `hv_launch_golden_j613`); `build-standalone.sh` passes `--board`.
- A stage failure after VALIDATE fell back to the proxy with `hv_init` and NVMe
  still up. Now `nvme_shutdown` runs, and after `hv_init` the runtime reboots
  instead (there is no inverse of `hv_init` upstream; hv_init starts the secondaries, which
  spin in m1n1 code that a chainload would overwrite).
  After the reboot the 3 s USB window lets an attached host take the proxy.
  A deterministic failure after `hv_init` with no host attached will reboot in
  a loop; the way back above applies.
