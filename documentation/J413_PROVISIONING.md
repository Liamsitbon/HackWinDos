# J413 UEFI environment and installation media

## External Windows Setup media

Use a freshly allocated FAT32 USB partition and the mounted Microsoft ARM64
ISO. Keep the disk's existing volumes in place. Identify the new FAT32 volume's
GPT partition UUID with `diskutil info` before staging.

```sh
python3 tools/j413_setup_bundle.py --usb-media --source /path/to/mounted/ARM64-ISO \
    --volume /Volumes/WINSETUP --partition-uuid <WINSETUP-PARTUUID> --apply
```

The tool validates that the volume is FAT32 on external USB storage. It checks
both WIMs, splits the installation image for FAT32, and makes
`EFI/BOOT/BOOTAA64.EFI` available once the Setup files are in place. USB
discovery uses the EFI application's exact standard path; it does not require
rebinding the firmware's internal fallback UUID to the USB partition.

Apple Silicon starts through the internal Asahi UEFI-only stub and its system
ESP. Stage and verify USB Setup separately. After provisioning an internal ESP,
the USB path uses `scripts/install-j413-usb-discovery.py` with its measured
`--esp-uuid` and the recorded build `--image-sha256`. The installer backs up
the official bootstrap before replacing it with the manifested J413 bundle. A blank partition for the
installed operating system may be prepared, but Windows media presence says
nothing about eligibility for installation onto a USB disk.

## Dedicated internal Windows Setup partition

The UEFI stub starts from its existing Asahi ESP. A separate internal Microsoft
Basic Data partition formatted FAT32 can hold Windows Setup. Allow space for
the installer payloads, including both split WIM files. Determine both GPT
partition UUIDs with `diskutil info` before proceeding.

A verified USB Setup volume with a J413 media manifest can be copied directly
to the new internal FAT32 volume. The clone verifies the source headers and
manifest, hashes the copied files and reuses the existing split WIMs. It
publishes the ARM64 fallback loader after the other payloads.

```sh
python3 tools/j413_setup_bundle.py --internal-copy --source /Volumes/WINSETUP \
  --volume /Volumes/J413SETUP --partition-uuid "$setup_uuid" --apply
python3 tools/check_j413_setup.py /Volumes/J413SETUP --verify-payload
python3 tools/j413_direct_setup.py --partition-uuid "$setup_uuid"
J413_EARLY_LOG_ESP="$asahi_esp_uuid" scripts/build-j413-boot-experiment.sh
```

For the recorded EXP-085 build, open
[`install-j413-boot.command`](../scripts/install-j413-boot.command) in Finder or
run it from Terminal. It uses the pinned ESP, build hash, and internal Setup
mount. Run `scripts/install-j413-boot.command --dry-run` to check them before
installation. Use the explicit installer command below for a different build
or boot environment.

The new `boot.bin` stores the Setup partition UUID. In the installer command,
use the Asahi ESP UUID and the SHA-256 from that build. Pass the separate Setup
mount to preflight both partitions and verify the installation media.

```sh
python3 scripts/install-j413-usb-discovery.py --dry-run --esp-uuid "$asahi_esp_uuid" \
  --image-sha256 "$boot_bin_sha256" --setup-volume /Volumes/J413SETUP
sudo /usr/bin/python3 scripts/install-j413-usb-discovery.py --esp-uuid "$asahi_esp_uuid" \
  --image-sha256 "$boot_bin_sha256" --setup-volume /Volumes/J413SETUP
```

Choose `I` from UEFI BOOT for internal Setup. The 30-second automatic path
tries detected USB loaders first, then the configured Setup partition. If the
manually selected internal option fails to load or returns to UEFI, the firmware
continues with eligible USB loaders. The internal partition holds the Setup
source. Windows installation and its target disk are a separate step.

## Measured internal provisioning profile

The operator explicitly requested proceeding with a real boot environment after
the former Asahi/UEFI installation was deleted. This script is a bounded profile
for the measured Mac14,2 with the 256GB Apple SSD and the original three-partition
ISC/macOS/Recovery layout. It stops for a different layout, existing UEFI install,
other disk capacity, wrong source volume, or changed upstream bytes.

```sh
python3 scripts/provision-j413-uefi.py --plan-only
python3 scripts/provision-j413-uefi.py --launch
```

The second command opens Terminal. It preserves the generated local installer
image on the connected USB, verifies the copy, and replaces its original path
with a symlink. Original Microsoft installer files remain at the source. It
then requests administrator authentication through the normal Terminal prompt;
owner authentication for Apple's `bless` is also performed in that Terminal.
Passwords are never sent to the change/experiment ledger.

The reviewed Asahi v0.9.2 archive and UEFI-only package are hash-pinned. The
unmodified official installer owns APFS/stub creation, vendor firmware,
boot-policy preparation and owner authentication. A narrow adapter selects only
the internal measured store and a 9.5GB FAT ESP, labels the new environment
`HackWinDos UEFI`, and sets the macOS container to 233GB (1MiB aligned). It
preserves ISC and Recovery and disables the whole-disk, alternate-disk and
existing-container actions. It never triggers shutdown/reboot or telemetry.

This measured allocation leaves about 34GB free in macOS after moving the
generated image. The wrapper checks a 32GB macOS free-space floor and Apple's live preferred APFS minimum, and now requires an additional 8GB of build
headroom before a future provisioning run. This is an explicit deviation from Asahi's ordinary
38GB free-space policy; it is scoped to this requested development profile.
The completed run initially passed the 32GB planning check, but compiler/VM
activity later left about 27.5GB free. That observed result is retained in the
ledger; the added 8GB admission reserve corrects the insufficient planning
margin for future runs. It does not retroactively change the completed result.
If the actual freed space or resize limits differ, provisioning stops.

After the official host installation, the script reads the **new** ESP PARTUUID,
rebinds/rebuilds the direct firmware for that identity, and uses the existing
transactional installer to back up the official bootstrap, stage complete Setup
on the same ESP and replace the candidate atomically. Build and install phases
append before/after records to `investigation/EXPERIMENTS.md`. Failed provisioning
is not automatically erased, repaired or retried.

Apple's owner-authenticated Recovery enrollment is still required after host
installation. Native Windows boot, USB input/storage and GPU acceleration remain
separate, unqualified checkpoints. The wrapper's success message must not be
interpreted as those outcomes.

Source inspection: official asahi-installer `e93743d52178b3e26e428fa05174ef549abf30cb`
and the actual v0.9.2 package `main.py`, `diskutil.py`, `osinstall.py`, `stub.py`,
`system.py` and boot chain. The adapter calls the official MIT-licensed runtime;
it does not copy a Linux driver or change hardware register/IRQ/DMA behavior.
The full upstream license remains in the pinned installer archive. The current
source/disk plan and byte identities are saved privately under `.local/asahi-uefi`.
Recovery is the original macOS boot chain plus the retained official bootstrap
and manifested development images.
