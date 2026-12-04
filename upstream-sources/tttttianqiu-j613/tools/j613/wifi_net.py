#!/usr/bin/env python3
"""J613 built-in Wi-Fi: the saved networks and the structs m1n1 (wlan.c, brcm.h) takes.

`j613 wifi add "<name>"` (password prompted, not echoed) or `j613 wifi "<name>"
["<password>"]` adds a network to firmware/wifi-net or changes its password (JSON
{"networks": [{"ssid", "password"}, ...]}, at most 8, mode 0600, git-ignored with the rest
of firmware/; the older single-network {"ssid", "password"} file still reads).
run_uefi.py hands all of them to m1n1 as struct wlan_nets (P_HV_WIFI stage 3; stage 2 with
the first one for older m1n1), and m1n1 joins the strongest one it finds (brcm_conn.c).
The WPA2 PMK is derived here the way wpa_supplicant does (IEEE 802.11i:
PBKDF2-HMAC-SHA1(passphrase, SSID, 4096 rounds, 32 bytes)); the passphrase goes along so
the firmware can derive the PMK itself and for WPA3 (SAE), which needs the password.
Nothing here prints a password.
"""
import hashlib
import json
import os
import struct
import sys

WLAN_NET_MAGIC = 0x54454E57  # "WNET", wlan.h
WLAN_NET_FMT = "<II32s32sI64s"  # magic, ssid_len, ssid[32], pmk[32], pass_len, pass[64]
WLAN_NETS_MAGIC = 0x53544E57  # "WNTS", wlan.h
WLAN_MAX_NETS = 8
WLAN_NETS_FMT = "<II" + "140s" * WLAN_MAX_NETS  # magic, count, struct wlan_net net[8]
WLAN_NETS_SIZE = 8 + 140 * WLAN_MAX_NETS
FW_SET_FIELDS = ("fw", "fw_len", "nvram", "nvram_len", "clm", "clm_len", "txcap",
                 "txcap_len", "sig", "sig_len", "seed", "cal", "cal_len", "mac")  # brcm.h


def wpa2_pmk(ssid, passphrase):
    """32-byte PMK for a WPA2-Personal network; a 64-hex-digit "password" is the PMK."""
    if len(passphrase) == 64 and all(c in "0123456789abcdefABCDEF" for c in passphrase):
        return bytes.fromhex(passphrase)
    return hashlib.pbkdf2_hmac("sha1", passphrase.encode("utf-8"), ssid, 4096, 32)


def check(ssid, passphrase):
    """Raise ValueError when the network cannot be a WPA2-Personal one."""
    if not 1 <= len(ssid) <= 32:
        raise ValueError(f"network name must be 1..32 bytes (is {len(ssid)})")
    raw = passphrase.encode("utf-8")
    hexkey = len(passphrase) == 64 and all(c in "0123456789abcdefABCDEF" for c in passphrase)
    if not hexkey and not 8 <= len(raw) <= 63:
        raise ValueError("Wi-Fi password must be 8..63 characters (or 64 hex digits, WPA2 only)")
    if not hexkey and any(not 32 <= b <= 126 for b in raw):
        raise ValueError("Wi-Fi passwords are printable ASCII here (IEEE 802.11i)")


def pack_wlan_net(ssid, passphrase):
    """struct wlan_net for P_HV_WIFI stage 2 (wlan.h)."""
    check(ssid, passphrase)
    pmk = wpa2_pmk(ssid, passphrase)
    hexkey = len(passphrase) == 64 and pmk == bytes.fromhex(passphrase)
    raw = b"" if hexkey else passphrase.encode("ascii")
    return struct.pack(WLAN_NET_FMT, WLAN_NET_MAGIC, len(ssid), ssid, pmk, len(raw), raw)


def pack_wlan_nets(nets):
    """struct wlan_nets for P_HV_WIFI stage 3 (wlan.h): every saved network."""
    if len(nets) > WLAN_MAX_NETS:
        raise ValueError(f"at most {WLAN_MAX_NETS} networks")
    packed = [pack_wlan_net(ssid, pw) for ssid, pw in nets]
    packed += [bytes(140)] * (WLAN_MAX_NETS - len(packed))
    return struct.pack(WLAN_NETS_FMT, WLAN_NETS_MAGIC, len(nets), *packed)


def pack_fw_set(**kw):
    """struct brcm_fw_set for P_HV_WIFI stage 1 (brcm.h): 14 little-endian u64."""
    unknown = set(kw) - set(FW_SET_FIELDS)
    if unknown:
        raise ValueError(f"unknown brcm_fw_set fields {sorted(unknown)}")
    return struct.pack("<14Q", *(int(kw.get(k, 0)) for k in FW_SET_FIELDS))


def mac_u64(mac):
    """6 MAC bytes in the low bytes of brcm_fw_set.mac (0 = keep the firmware's)."""
    return int.from_bytes((mac or b"")[:6].ljust(8, b"\0"), "little") if mac else 0


def _entries(path):
    """The raw {"ssid", "password"} entries of firmware/wifi-net ([] when missing/broken)."""
    try:
        with open(path, encoding="utf-8") as f:
            d = json.load(f)
    except (OSError, ValueError):
        return []
    if isinstance(d, dict) and "networks" in d:
        d = d["networks"]
    elif isinstance(d, dict):
        d = [d]  # the single-network file of builds 51/52
    return d if isinstance(d, list) else []


def load_all(path):
    """[(ssid bytes, passphrase), ...] in the saved order; entries that are not a network
    (hand-edited) are left out."""
    nets = []
    for e in _entries(path):
        try:
            ssid = e["ssid"].encode("utf-8")
            check(ssid, e["password"])
        except (ValueError, KeyError, TypeError, AttributeError):
            continue
        if all(ssid != s for s, _ in nets):
            nets.append((ssid, e["password"]))
    return nets[:WLAN_MAX_NETS]


def load(path):
    """The first saved network (ssid bytes, passphrase), or None."""
    nets = load_all(path)
    return nets[0] if nets else None


def _write(path, nets):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    # O_CREAT's mode only applies to a new file: tighten an existing one (an older,
    # wider-mode wifi-net) before a password is written into it
    os.fchmod(fd, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        json.dump({"networks": [{"ssid": s.decode("utf-8"), "password": p} for s, p in nets]}, f)


def save(path, ssid, passphrase):
    """Add the network, or change the password of the saved one with that name.
    Returns True when it was new."""
    raw = ssid.encode("utf-8")
    check(raw, passphrase)
    nets = load_all(path)
    for i, (s, _) in enumerate(nets):
        if s == raw:
            nets[i] = (raw, passphrase)
            _write(path, nets)
            return False
    if len(nets) >= WLAN_MAX_NETS:
        raise ValueError(f"already {WLAN_MAX_NETS} networks saved; forget one first "
                         f"(j613 wifi forget \"<name>\")")
    _write(path, nets + [(raw, passphrase)])
    return True


def forget(path, ssid=None):
    """Drop one network (by name), or all of them (the file goes, as before).
    Returns False when there was no such network."""
    if ssid is None:
        try:
            os.remove(path)
        except FileNotFoundError:
            return False
        return True
    nets = load_all(path)
    keep = [(s, p) for s, p in nets if s != ssid.encode("utf-8")]
    if len(keep) == len(nets):
        return False
    if keep:
        _write(path, keep)
    else:
        os.remove(path)
    return True


def _names(nets):
    return ", ".join('"' + s.decode("utf-8", "replace") + '"' for s, _ in nets)


def _ask_password(ssid):
    import getpass
    pw = getpass.getpass(f"password for {ssid}: ")
    if getpass.getpass("again: ") != pw:
        raise ValueError("the two passwords differ")
    return pw


def main(argv):
    import argparse
    ap = argparse.ArgumentParser(description="J613 Wi-Fi networks for the next runs")
    ap.add_argument("--file", default="firmware/wifi-net")
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("set", help="add a network or change its password (prompted when "
                                   "left out)")
    s.add_argument("ssid")
    s.add_argument("password", nargs="?")
    s = sub.add_parser("add", help="add a network or change its password (always prompted, "
                                   "never echoed)")
    s.add_argument("ssid")
    sub.add_parser("show", help="which networks the next runs try (no passwords)")
    sub.add_parser("list", help="the saved networks, one per line (no passwords)")
    s = sub.add_parser("forget", help="forget one network, or all when no name is given")
    s.add_argument("ssid", nargs="?")
    a = ap.parse_args(argv)
    if a.cmd in ("set", "add"):
        pw = getattr(a, "password", None)
        if a.cmd == "set" and pw is None and os.environ.get("J613_WIFI_PASSWORD_SET") == "1":
            pw = os.environ.get("J613_WIFI_PASSWORD", "")  # scripts/j613: kept out of argv
        try:
            if pw is None:
                pw = _ask_password(a.ssid)
            new = save(a.file, a.ssid, pw)
        except (ValueError, EOFError) as e:
            print(f"not saved: {e or 'no password'}")
            return 1
        nets = load_all(a.file)
        print(f"{'saved' if new else 'password changed'}: \"{a.ssid}\" "
              f"(WPA2/WPA3-Personal); {len(nets)} saved: {_names(nets)}; "
              f"the next runs join the strongest one in range")
    elif a.cmd == "show":
        nets = load_all(a.file)
        print(f"Wi-Fi nets : {_names(nets)}" if nets else "Wi-Fi nets : none")
    elif a.cmd == "list":
        nets = load_all(a.file)
        for s, _ in nets:
            print(s.decode("utf-8", "replace"))
        if not nets:
            print('no saved network (j613 wifi add "<name>")')
    elif a.cmd == "forget":
        if forget(a.file, a.ssid):
            print(f"Wi-Fi network \"{a.ssid}\" forgotten" if a.ssid else
                  "all Wi-Fi networks forgotten")
        elif a.ssid:
            print(f"no saved network \"{a.ssid}\"")
            return 1
        else:
            print("no saved network")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
