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
| `j613 clock` → `/chosen wom-wall-clock` | — | **missing**: m1n1 has no RTC reader. Asahi's rtc-macsmc needs the SMC counter plus an offset from PMU NVMEM. Without it Mu uses its default time (2019-01) |
| Built-in Wi-Fi (`j613 wifi …`) | — | **missing**: another agent's area; it would also need the Wi-Fi firmware and the network on the ESP |
| `HV.map_essential` PMGR/other tracers; `HV.start` disabling the other iodevs | — | **missing**: pass-through, as on J313 standalone |
| `--wdt-cpu` | — | not ported (opt-in, off in assisted mode too) |
| Host-only: hv.log | `hv_j613_log.c`: RAM ring + `m1n1/j613-standalone.log` on the ESP (see "Reading the log") | ported, tested (`hv_j613_logring_test`, `tests/rust_esp_log`) |
| Host-only: browser FB viewer, telemetry, SIGINT snapshot, `hv.run_shell` | — | assisted only (no host) |

## What boot.bin does on hardware

- **Today (installed boot.bin, J313 layout id):** PREFLIGHT FAIL → "Running proxy...".
- **With this build, no conf or `standalone=off`:**
  - The log says "Standalone J613: …".
  - NVMe is initialized and shut down again.
  - Then "Running proxy...".
  - With a conf that says `standalone=off` (and `log=esp`, the default),
    m1n1 first writes `m1n1/j613-standalone.log` on that ESP. Without a conf
    nothing is written.
  
  The Hackintosh workflow is the same as today.
- **With `standalone=on`:** Windows starts without the Hackintosh.
  - The display is the panel mirror (`screen=on`).
  - The trackpad works if its firmware is on the ESP.
  - Windows has no Wi-Fi and the clock reads 2019-01.
  - There is no hv.log. `m1n1/j613-standalone.log` on the ESP holds m1n1's
    log up to the moment Windows starts (see "Reading the log"). Guest UART
    output goes to the physical UART.
  - Once hv_start runs there is no proxy fallback. A hypervisor crash reboots
    the Air, which then runs boot.bin again and may boot-loop.

## Reading the log (no host)

m1n1 keeps its own console output and writes it to the stub ESP, so a failed
standalone boot leaves something to read.

What is written:

- File: `m1n1/j613-standalone.log` on the ESP that holds
  `m1n1/j613-standalone.conf`. No other file is written, and the `m1n1`
  folder is never created.
- Size: at most 256 KiB. The file is overwritten on each boot, with the
  newest output kept.
- A write is refused, and the file left as it was, in three cases:
  - the volume is marked dirty, for example macOS did not unmount it cleanly;
  - the write would leave less than 1 MiB free;
  - the data is over the 256 KiB bound.
- Switch: `log=esp` (default) or `log=off` in `j613-standalone.conf`. Without
  a valid conf nothing is written.

When it is written (`hv_autonomous_runtime_j613.c`):

1. After the VALIDATE stage fails or finds `standalone=off`, before the proxy
   fallback.
2. After any later stage fails, before the proxy fallback. NVMe is still up
   and the guest has not run.
3. Once, right before `hv_start`. After that, m1n1 never writes the ESP in
   that boot (`hv_j613_log_seal`).

Why there is no later write: from `hv_start` on, Windows drives the SSD
through the virtual NVMe (`hv_nvme.c`). That uses the same controller and
queue as m1n1's own `nvme_read`/`nvme_write`. Windows can also mount the ESP.
A write from the hypervisor tick would race the guest's I/O and its FAT cache,
so there is no periodic write.

The RAM ring (`hv_j613_log.c`, `hv_j613_logring.c`):

- It starts at the beginning of the J613 path. It first gets the console
  history that m1n1 still holds (the last 8 KiB), then every console line,
  the hypervisor's included.
- It sits in 256 KiB right below the guest RAM, when that RAM is above the
  m1n1 heap. It also stays clear of these:
  - the boot framebuffer;
  - every `/chosen/memory-map` and `/chosen/carveout-memory-map` entry;
  - the MCC carveouts.
- Each write is cleaned to DRAM. The runtime's heap check then uses the ring
  as its limit. If the heap ever grows into the ring, the ring stops.
- If there is no room below the guest, the ring is on the heap, for this boot
  only.

### Does the log survive a crash after hv_start?

Only if DRAM keeps its contents through the reset. **Not verified for this
path.** What the sources show:

- xnu (`pexpert/arm/pe_init.c`) keeps its panic log in RAM: iBoot's panic
  region (`/pram` "reg", `/chosen/embedded-panic-log-size`). It expects iBoot
  to "extract panic log from previous session crash". So on Apple Silicon at
  least that region survives the panic reset, and iBoot reads it.
- Nothing found says that other DRAM survives. m1n1's crash path is
  `flush_and_reboot()` → `reboot()` (`start.S`) → `wdt_reboot()`, a watchdog
  reset.
- On the next boot, iBoot, the stub m1n1 and boot.bin all run before the ring
  is read. Any of them could reuse that RAM.

So the ring checks itself:

- It has a magic, its size, a boot number and a check value. Only `head`
  changes, with one aligned store.
- The next standalone boot reads it before reformatting. If the header is
  intact, the file gets a "previous boot N (recovered from RAM after the
  reset)" section before this boot's output (at most 96 KiB of it, unprintable
  bytes shown as `?`).
- The file's second line always says `previous boot: recovered…` or
  `previous boot: none`. That line answers the question on hardware.
- The ring does not use iBoot's `/pram` region, because iBoot reads that
  region after a reset and its handling of foreign data there is unknown.

Boot loop: each boot rewrites the file. The file then holds the previous
boot's crash (if DRAM survived) and the current boot up to `hv_start`.

### Reading it from macOS on the Air

The ESP is the stub's EFI partition, the same `diskXsY` that
`scripts/install-esp.sh` takes. Mount it read-only, so reading cannot change
it:

```sh
diskutil list                     # the stub's EFI partition, e.g. disk0s4
diskutil mount readOnly disk0s4   # prints the mount point, e.g. /Volumes/EFI
cat /Volumes/EFI/m1n1/j613-standalone.log
diskutil unmount disk0s4
```

If the volume name differs, `diskutil info disk0s4 | grep "Mount Point"` shows
it. If macOS reports the volume as dirty, run First Aid on it in Disk Utility
before the next standalone boot: m1n1 does not write to a dirty volume.

Things to check in the file:

- `ring: RAM below the guest at 0x…` (persistent placement) or `heap, this boot
  only`.
- `previous boot: recovered…`: DRAM survived the reset.
- The last lines before `entering guest`: how far the boot got.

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
4. Log check, done along the way: after any run, read
   `m1n1/j613-standalone.log` from macOS ("Reading the log").
   - Step 1 with a conf saying `standalone=off`: the file must exist and end
     in the proxy fallback.
   - Step 2: it must end in `entering guest`.
   - After a crash that rebooted the Air into another standalone boot: the
     second line says whether DRAM kept the previous boot's ring.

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
