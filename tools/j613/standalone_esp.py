#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""J613 standalone boot: the Wi-Fi files for the stub ESP (docs/J613-STANDALONE.md "Wi-Fi").

Without the Hackintosh, m1n1 (hv_j613_wifi.c) reads what run_uefi.py would hand it from
the ESP that holds m1n1/j613-standalone.conf:

  m1n1/wifi/firmware.cpio   newc cpio, one member brcm/<name> per firmware file, named the
                            way asahi-installer installs them (wifi_fw.Collection.files()),
                            NVRAM text already processed; only the J613 board (apple,dnieper)
                            and chip (4388). m1n1 picks from it at boot like wifi_fw.select()
                            does, with the chip revision, OTP and antenna it reads itself.
  m1n1/wifi/networks.bin    the saved networks (firmware/wifi-net, `j613 wifi add`) as
                            struct wlan_nets (wlan.h, wifi_net.pack_wlan_nets): 1128 bytes,
                            little-endian; magic "WNTS", count, 8 x struct wlan_net (magic
                            "WNET", name length, name[32], WPA2 PMK[32], password length,
                            password[64]). Holds the passwords in plain text, like
                            firmware/wifi-net: written with mode 0600, never printed.

This only writes into OUTDIR (a new or empty folder), laid out like the ESP, so the folder's
m1n1/ goes onto the ESP as it is. It never touches a disk or a mounted ESP itself.
"""
import hashlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wifi_fw  # noqa: E402
import wifi_net  # noqa: E402

FIRMWARE_PATH = "m1n1/wifi/firmware.cpio"
NETWORKS_PATH = "m1n1/wifi/networks.bin"
MEMBER_DIR = "brcm/"
CPIO_MAX = 64 * 1024 * 1024  # hv_j613_wifi.c WIFI_CPIO_MAX


def cpio_newc(members):
    """A newc ("070701") cpio of [(name, bytes)], deterministic (no times, owners)."""
    out = bytearray()

    def add(name, data, ino, mode, nlink):
        raw = name.encode("utf-8") + b"\0"
        out.extend(b"070701" + b"".join(b"%08X" % v for v in (
            ino, mode, 0, 0, nlink, 0, len(data), 0, 0, 0, 0, len(raw), 0)))
        out.extend(raw)
        out.extend(b"\0" * (-len(out) % 4))
        out.extend(data)
        out.extend(b"\0" * (-len(out) % 4))

    for i, (name, data) in enumerate(members, 1):
        add(name, data, i, 0o100644, 1)
    add("TRAILER!!!", b"", 0, 0, 1)
    return bytes(out)


def board_of(name):
    """'brcmfmac4388c0-pcie.apple,dnieper-HRPN-u-7.5-X0.txt' -> ('4388c0', 'apple,dnieper-HRPN-u-7.5-X0')"""
    head, _, rest = name.partition("-pcie.")
    return head[len("brcmfmac"):], rest.rsplit(".", 1)[0]


def firmware_members(wifi_root, chip="4388", board=wifi_fw.BOARD_J613):
    """[(member name, bytes)] for m1n1/wifi/firmware.cpio: every installable file of that
    chip and board (all steppings, modules, vendors, versions and antennas, because the
    revision and OTP are only known on the Air at boot)."""
    col = wifi_fw.Collection(wifi_root)
    members = []
    for name, ref in sorted(col.files().items()):
        base, bt = board_of(name)
        if chip and not base.startswith(chip):
            continue
        if board and bt != board and not bt.startswith(board + "-"):
            continue
        if name.endswith(".txt"):
            data = col.nvram[ref.path]
        else:
            with open(ref.path, "rb") as f:
                data = f.read()
        members.append((MEMBER_DIR + name, data))
    return members


def make_files(wifi_root, nets_path=None, chip="4388", board=wifi_fw.BOARD_J613):
    """{ESP path: bytes}. Raises ValueError when there is nothing to boot."""
    members = firmware_members(wifi_root, chip, board)
    if not any(n.endswith(".bin") for n, _ in members):
        raise ValueError(f"no {chip} firmware for {board} in {wifi_root} (`j613 wififw` first)")
    files = {FIRMWARE_PATH: cpio_newc(members)}
    if len(files[FIRMWARE_PATH]) > CPIO_MAX:
        raise ValueError(f"firmware.cpio is {len(files[FIRMWARE_PATH])} bytes, m1n1 reads at "
                         f"most {CPIO_MAX}")
    nets = wifi_net.load_all(nets_path) if nets_path else []
    if nets:
        files[NETWORKS_PATH] = wifi_net.pack_wlan_nets(nets)
    return files, members, nets


def write_tree(out_dir, files):
    """Write files under out_dir (must be new or empty). Returns the written paths."""
    if os.path.exists(out_dir) and (not os.path.isdir(out_dir) or os.listdir(out_dir)):
        raise ValueError(f"{out_dir} exists and is not an empty folder; give a new one "
                         f"(this tool never writes into an existing tree such as an ESP)")
    written = []
    for rel, data in sorted(files.items()):
        path = os.path.join(out_dir, *rel.split("/"))
        os.makedirs(os.path.dirname(path), exist_ok=True)
        secret = rel == NETWORKS_PATH
        fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600 if secret else 0o644)
        with os.fdopen(fd, "wb") as f:
            f.write(data)
        written.append(path)
    return written


def main(argv):
    import argparse
    ap = argparse.ArgumentParser(
        description="Make the J613 standalone Wi-Fi files for the stub ESP (into a folder)")
    ap.add_argument("out", help="new or empty folder; gets m1n1/wifi/... as on the ESP")
    ap.add_argument("--wifi-dir", default="firmware/wifi",
                    help="the macOS firmware folders (`j613 wififw`), or "
                         "/usr/share/firmware/wifi in macOS on the Air")
    ap.add_argument("--nets", default="firmware/wifi-net",
                    help="saved networks (`j613 wifi add`)")
    ap.add_argument("--no-networks", action="store_true",
                    help="firmware only (then use wifi=boot, or add networks.bin later)")
    ap.add_argument("--chip", default="4388")
    ap.add_argument("--board", default=wifi_fw.BOARD_J613)
    a = ap.parse_args(argv)
    if not os.path.isdir(a.wifi_dir):
        print(f"no firmware folder {a.wifi_dir} (`j613 wififw` first)")
        return 1
    try:
        files, members, nets = make_files(a.wifi_dir, None if a.no_networks else a.nets,
                                          a.chip, a.board)
        write_tree(a.out, files)
    except (ValueError, OSError) as e:
        print(f"nothing written: {e}")
        return 1
    cpio = files[FIRMWARE_PATH]
    steppings = sorted({board_of(n.split("/", 1)[1])[0] for n, _ in members})
    print(f"wrote {a.out}/ (copy its m1n1 folder onto the stub ESP, docs/J613-STANDALONE.md):")
    print(f"  {FIRMWARE_PATH}  {len(cpio)} bytes, {len(members)} files, steppings "
          f"{', '.join(steppings)}, sha256 {hashlib.sha256(cpio).hexdigest()[:16]}")
    if nets:
        names = ", ".join('"' + s.decode("utf-8", "replace") + '"' for s, _ in nets)
        print(f"  {NETWORKS_PATH}  {len(files[NETWORKS_PATH])} bytes, {len(nets)} network(s): "
              f"{names} (passwords inside, mode 0600: delete the folder once copied)")
        print("then in m1n1/j613-standalone.conf:  wifi=on")
    else:
        why = "--no-networks" if a.no_networks else f"no saved network in {a.nets}"
        print(f"  no {NETWORKS_PATH} ({why})")
        print("then in m1n1/j613-standalone.conf:  wifi=boot")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
