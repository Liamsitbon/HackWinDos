"""J613 Wi-Fi host side: WPA2 PMK, the network file, and the structs m1n1 takes
(tools/j613/wifi_net.py against m1n1_windows/src/brcm.h and wlan.h)."""
import os
import re
import stat
import struct
from pathlib import Path

import pytest

from tools.j613 import wifi_net

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "m1n1_windows/src"


def c_struct_fields(header, name):
    text = (SRC / header).read_text()
    body = re.search(r"struct %s \{(.*?)\n\};" % name, text, re.S).group(1)
    body = re.sub(r"/\*.*?\*/", "", body, flags=re.S)
    fields = []
    for decl in body.split(";"):
        decl = decl.strip()
        if not decl:
            continue
        ctype, names = decl.split(None, 1)
        for n in names.split(","):
            n = n.strip()
            m = re.match(r"(\w+)(?:\[(\d+)\])?$", n)
            fields.append((ctype, m.group(1), int(m.group(2) or 1)))
    return fields


def test_pmk_ieee_80211i_vectors():
    # IEEE 802.11i-2004 Annex H.4 test vectors
    assert wifi_net.wpa2_pmk(b"IEEE", "password").hex() == \
        "f42c6fc52df0ebef9ebb4b90b38a5f902e83fe1b135a70e23aed762e9710a12e"
    assert wifi_net.wpa2_pmk(b"ThisIsASSID", "ThisIsAPassword").hex() == \
        "0dc0d6eb90555ed6419756b9a15ec3e3209b63df707dd508d14581f8982721af"
    hexkey = "00112233445566778899aabbccddeeff" * 2
    assert wifi_net.wpa2_pmk(b"x", hexkey) == bytes.fromhex(hexkey)


def test_fw_set_matches_brcm_h():
    fields = c_struct_fields("brcm.h", "brcm_fw_set")
    assert all(t == "u64" and n == 1 for t, _, n in fields)
    assert tuple(f for _, f, _ in fields) == wifi_net.FW_SET_FIELDS
    blob = wifi_net.pack_fw_set(fw=1, fw_len=2, cal=3, cal_len=4, mac=wifi_net.mac_u64(b"\x11\x22\x33\x44\x55\x66"))
    vals = struct.unpack("<14Q", blob)
    assert vals[0:2] == (1, 2) and vals[11:13] == (3, 4)
    assert vals[13].to_bytes(8, "little") == b"\x11\x22\x33\x44\x55\x66\0\0"
    with pytest.raises(ValueError):
        wifi_net.pack_fw_set(bogus=1)


def test_wlan_net_matches_wlan_h():
    fields = c_struct_fields("wlan.h", "wlan_net")
    assert [(t, f, n) for t, f, n in fields] == [
        ("u32", "magic", 1), ("u32", "ssid_len", 1), ("u8", "ssid", 32), ("u8", "pmk", 32),
        ("u32", "pass_len", 1), ("char", "pass", 64)]
    assert struct.calcsize(wifi_net.WLAN_NET_FMT) == 140
    assert "0x54454e57" in (SRC / "wlan.h").read_text().lower()
    blob = wifi_net.pack_wlan_net(b"IEEE", "password")
    magic, slen, ssid, pmk, plen, pw = struct.unpack(wifi_net.WLAN_NET_FMT, blob)
    assert magic == wifi_net.WLAN_NET_MAGIC == 0x54454E57
    assert (slen, ssid[:4], plen, pw[:8]) == (4, b"IEEE", 8, b"password")
    assert pmk.hex().startswith("f42c6fc5")
    # a 64-hex-digit key is the PMK itself; no passphrase goes along
    blob = wifi_net.pack_wlan_net(b"net", "ab" * 32)
    _, _, _, pmk, plen, _ = struct.unpack(wifi_net.WLAN_NET_FMT, blob)
    assert pmk == b"\xab" * 32 and plen == 0


@pytest.mark.parametrize("ssid,pw", [(b"", "password"), (b"x" * 33, "password"),
                                     (b"net", "short"), (b"net", "p" * 64),
                                     (b"net", "pässwörd123")])
def test_rejects_what_wpa2_personal_cannot_be(ssid, pw):
    with pytest.raises(ValueError):
        wifi_net.pack_wlan_net(ssid, pw)


def test_network_file_is_private(tmp_path):
    f = tmp_path / "firmware" / "wifi-net"
    wifi_net.save(str(f), "Café WLAN", "correct horse battery")
    assert stat.S_IMODE(f.stat().st_mode) == 0o600
    assert wifi_net.load(str(f)) == ("Café WLAN".encode(), "correct horse battery")
    assert wifi_net.main(["--file", str(f), "forget"]) == 0
    assert wifi_net.load(str(f)) is None


def test_show_never_prints_the_password(tmp_path, capsys):
    f = tmp_path / "wifi-net"
    wifi_net.save(str(f), "Home", "s3cret-passphrase")
    wifi_net.main(["--file", str(f), "show"])
    out = capsys.readouterr().out
    assert "Home" in out and "s3cret" not in out


def test_save_tightens_an_existing_wider_file(tmp_path):
    f = tmp_path / "wifi-net"
    f.write_text("{}")
    os.chmod(f, 0o644)
    wifi_net.save(str(f), "Home", "s3cret-passphrase")
    assert f.stat().st_mode & 0o777 == 0o600


def test_hand_edited_file_is_no_network(tmp_path):
    f = tmp_path / "wifi-net"
    f.write_text('{"ssid": 5, "password": "s3cret-passphrase"}')
    assert wifi_net.load(str(f)) is None


def test_password_from_the_environment_is_not_echoed(tmp_path, capsys, monkeypatch):
    f = tmp_path / "wifi-net"
    monkeypatch.setenv("J613_WIFI_PASSWORD_SET", "1")
    monkeypatch.setenv("J613_WIFI_PASSWORD", "s3cret-passphrase")
    assert wifi_net.main(["--file", str(f), "set", "Home"]) == 0
    assert "s3cret" not in capsys.readouterr().out
    assert wifi_net.load(str(f)) == (b"Home", "s3cret-passphrase")


def test_run_uefi_wipes_the_join_structs_even_when_the_join_fails():
    src = open(os.path.join(os.path.dirname(__file__), "..", "run_uefi.py")).read()
    block = src[src.index("_netsaddr = _stage(wifi_net.pack_wlan_nets"):]
    block = block[:block.index("elif ok:")]
    # every call that hands keys to m1n1 sits in the try whose finally wipes both structs
    t, f = block.index("try:"), block.index("finally:")
    for call in ("_wifi_call(3, _netsaddr", "_wifi_call(4, 0", "_wifi_call(2, _netaddr"):
        assert t < block.index(call) < f
    assert block.index("_netaddr = 0") < t  # defined before anything can fail
    tail = block[f:]
    assert "iface.writemem(_netsaddr, bytes(wifi_net.WLAN_NETS_SIZE))" in tail
    assert "iface.writemem(_netaddr, bytes(140))" in tail
    assert wifi_net.struct.calcsize(wifi_net.WLAN_NET_FMT) == 140
    assert wifi_net.struct.calcsize(wifi_net.WLAN_NETS_FMT) == wifi_net.WLAN_NETS_SIZE


def test_wlan_nets_matches_wlan_h():
    text = (SRC / "wlan.h").read_text()
    body = re.search(r"struct wlan_nets \{(.*?)\n\};", text, re.S).group(1)
    body = re.sub(r"/\*.*?\*/", "", body, flags=re.S)
    assert [d.split() for d in body.split(";") if d.strip()] == [
        ["u32", "magic"], ["u32", "count"], ["struct", "wlan_net", "net[WLAN_MAX_NETS]"]]
    assert "#define WLAN_MAX_NETS 8" in text and "0x53544e57" in text.lower()
    assert "sizeof(struct wlan_nets) == 8 + 8 * 140" in text
    assert wifi_net.WLAN_NETS_SIZE == 8 + 8 * 140
    blob = wifi_net.pack_wlan_nets([(b"Home", "home-test-pass-1"), (b"Office", "ab" * 32)])
    assert len(blob) == wifi_net.WLAN_NETS_SIZE
    vals = struct.unpack(wifi_net.WLAN_NETS_FMT, blob)
    assert vals[0] == wifi_net.WLAN_NETS_MAGIC == 0x53544E57 and vals[1] == 2
    one = struct.unpack(wifi_net.WLAN_NET_FMT, vals[2])
    assert one[0] == wifi_net.WLAN_NET_MAGIC and one[1] == 4 and one[4] == 16
    two = struct.unpack(wifi_net.WLAN_NET_FMT, vals[3])
    assert two[1] == 6 and two[3] == b"\xab" * 32 and two[4] == 0  # hex key: PMK only
    assert vals[4:] == (bytes(140),) * 6
    with pytest.raises(ValueError):
        wifi_net.pack_wlan_nets([(b"n%d" % i, "home-test-pass-1") for i in range(9)])


def test_several_networks_add_change_forget(tmp_path, capsys):
    f = str(tmp_path / "firmware" / "wifi-net")
    assert wifi_net.save(f, "Home", "home-test-pass-1") is True
    assert wifi_net.save(f, "Office", "office-test-pass-2") is True
    assert wifi_net.save(f, "Home", "home-test-pass-9") is False  # new password, same place
    assert wifi_net.load_all(f) == [(b"Home", "home-test-pass-9"), (b"Office", "office-test-pass-2")]
    assert wifi_net.load(f) == (b"Home", "home-test-pass-9")
    assert stat.S_IMODE(os.stat(f).st_mode) == 0o600
    assert wifi_net.main(["--file", f, "list"]) == 0
    out = capsys.readouterr().out
    assert out.splitlines() == ["Home", "Office"] and "test-pass" not in out
    assert wifi_net.main(["--file", f, "forget", "Nope"]) == 1
    assert wifi_net.main(["--file", f, "forget", "Home"]) == 0
    assert wifi_net.load_all(f) == [(b"Office", "office-test-pass-2")]
    assert stat.S_IMODE(os.stat(f).st_mode) == 0o600
    assert wifi_net.main(["--file", f, "forget", "Office"]) == 0
    assert not os.path.exists(f)  # the last one gone: no file with old keys left
    for i in range(8):
        wifi_net.save(f, f"net{i}", "home-test-pass-1")
    with pytest.raises(ValueError):
        wifi_net.save(f, "net8", "home-test-pass-1")
    assert wifi_net.main(["--file", f, "forget"]) == 0  # no name: all of them
    assert not os.path.exists(f)
    assert "test-pass" not in capsys.readouterr().out


def test_old_single_network_file_still_reads(tmp_path):
    f = tmp_path / "wifi-net"
    f.write_text('{"ssid": "Home", "password": "home-test-pass-1"}')
    os.chmod(f, 0o600)
    assert wifi_net.load_all(str(f)) == [(b"Home", "home-test-pass-1")]
    wifi_net.save(str(f), "Office", "office-test-pass-2")
    assert wifi_net.load_all(str(f)) == [(b"Home", "home-test-pass-1"),
                                         (b"Office", "office-test-pass-2")]


def test_hand_edited_entries_are_skipped(tmp_path):
    f = tmp_path / "wifi-net"
    f.write_text('{"networks": [{"ssid": 5}, {"ssid": "Home", "password": "short"}, '
                 '{"ssid": "Office", "password": "office-test-pass-2"}, "junk"]}')
    assert wifi_net.load_all(str(f)) == [(b"Office", "office-test-pass-2")]


def test_add_prompts_twice_and_never_echoes(tmp_path, capsys, monkeypatch):
    f = str(tmp_path / "wifi-net")
    answers = iter(["home-test-pass-1", "home-test-pass-1"])
    import getpass
    monkeypatch.setattr(getpass, "getpass", lambda prompt="": next(answers))
    assert wifi_net.main(["--file", f, "add", "Home"]) == 0
    assert wifi_net.load_all(f) == [(b"Home", "home-test-pass-1")]
    answers = iter(["office-test-pass-2", "office-test-pass-3"])
    assert wifi_net.main(["--file", f, "add", "Office"]) == 1  # typo: nothing saved
    assert wifi_net.load_all(f) == [(b"Home", "home-test-pass-1")]
    out = capsys.readouterr().out
    assert "test-pass" not in out and "differ" in out
    # `add` has no password argument: it never lands in argv or the shell history
    with pytest.raises(SystemExit):
        wifi_net.main(["--file", f, "add", "Home", "home-test-pass-1"])
