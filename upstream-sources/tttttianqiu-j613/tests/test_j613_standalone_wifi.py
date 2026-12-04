# SPDX-License-Identifier: MIT
"""J613 standalone Wi-Fi: m1n1's C port (src/wlan_files.c) against the host's Python.

Without the Hackintosh, m1n1 picks the firmware, builds the NVRAM and checks the saved
networks itself (hv_j613_wifi.c), from the files tools/j613/standalone_esp.py writes for the
ESP. The C must choose exactly what tools/j613/wifi_fw.select() + nvram_blob() choose for
run_uefi.py, on the same fixture folders (tests/wifi_fw_fixture.py) and every chip
revision / OTP / antenna / MAC combination.
"""
import hashlib
import itertools
import os
import random
import re
import shutil
import stat
import struct
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "m1n1_windows/src"
sys.path.insert(0, str(ROOT / "tools" / "j613"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import standalone_esp  # noqa: E402
import wifi_fw  # noqa: E402
import wifi_fw_fixture  # noqa: E402
import wifi_net  # noqa: E402

KINDS = ["bin", "txt", "clm_blob", "txcap_blob", "sig"]

HARNESS = r"""
#define _POSIX_C_SOURCE 200809L
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "hv_cpio.h"
#include "sha256.h"
#include "wlan_files.h"

static size_t unhex(const char *s, unsigned char *out)
{
    size_t n = 0;
    if (!strcmp(s, "-"))
        return 0;
    for (; s[0] && s[1]; s += 2) {
        unsigned v;
        sscanf(s, "%2x", &v);
        out[n++] = (unsigned char)v;
    }
    return n;
}

static void put_hex(const unsigned char *p, size_t n)
{
    for (size_t i = 0; i < n; i++)
        printf("%02x", p[i]);
}

static void put_sha(const void *p, size_t n)
{
    unsigned char d[32];
    sha256(p, n, d);
    put_hex(d, 32);
}

static unsigned char *read_file(const char *path, size_t *n)
{
    FILE *f = fopen(path, "rb");
    static unsigned char buf[8 << 20];
    *n = fread(buf, 1, sizeof(buf), f);
    fclose(f);
    return buf;
}

int main(void)
{
    char *line = NULL;
    size_t cap = 0;
    static unsigned char a[1 << 20], b[1 << 20];
    static unsigned char cpio[8 << 20];
    size_t cpio_size = 0;

    while (getline(&line, &cap, stdin) > 0) {
        char *argv[8] = {0};
        int argc = 0;
        for (char *t = strtok(line, " \n"); t && argc < 8; t = strtok(NULL, " \n"))
            argv[argc++] = t;
        if (!argc)
            continue;
        if (!strcmp(argv[0], "cpio")) {
            size_t n;
            unsigned char *p = read_file(argv[1], &n);
            memcpy(cpio, p, n);
            cpio_size = n;
        } else if (!strcmp(argv[0], "sel")) {
            struct wlan_fw_ident id = {0};
            struct wlan_fw_choice c;
            id.chip = (unsigned short)strtoul(argv[1], NULL, 16);
            id.chiprev = (unsigned char)atoi(argv[2]);
            id.board = argv[3];
            if (strcmp(argv[4], "-")) {
                id.otp_valid = 1;
                sscanf(argv[4], "%16[^,],%16[^,],%16s", id.module, id.vendor, id.version);
            }
            if (strcmp(argv[5], "-"))
                snprintf(id.antenna, sizeof(id.antenna), "%s", argv[5]);
            size_t maclen = unhex(argv[6], a);
            if (!wlan_fw_select(cpio, cpio_size, &id, &c)) {
                printf("none\n");
                continue;
            }
            printf("base %s %d\n", c.base, c.without_nvram);
            for (int k = 0; k < WLAN_FW_KINDS; k++) {
                printf("%s %s ", wlan_fw_kind_ext[k], c.name[k][0] ? c.name[k] : "-");
                if (c.data[k])
                    put_sha(c.data[k], c.size[k]);
                else
                    printf("-");
                printf("\n");
            }
            if (c.data[WLAN_FW_TXT]) {
                size_t len;
                int rc = wlan_nvram_blob(c.data[WLAN_FW_TXT], c.size[WLAN_FW_TXT],
                                         maclen == 6 ? a : NULL, b, WLAN_NVRAM_BLOB_MAX, &len);
                printf("nvram %d ", rc);
                put_hex(b, rc ? 0 : len);
                printf("\n");
            }
        } else if (!strcmp(argv[0], "nv")) {
            size_t n = unhex(argv[1], a), len, maclen = unhex(argv[2], b + 512 * 1024);
            int rc = wlan_nvram_blob((const char *)a, n, maclen == 6 ? b + 512 * 1024 : NULL, b,
                                     WLAN_NVRAM_BLOB_MAX, &len);
            printf("%d ", rc);
            put_hex(b, rc ? 0 : len);
            printf("\n");
        } else if (!strcmp(argv[0], "seed")) {
            unsigned char out[WLAN_SEED_SIZE];
            size_t ns = unhex(argv[1], a), na = unhex(argv[2], b);
            wlan_seed_derive(a, ns, b, na, strtoull(argv[3], NULL, 10), out);
            put_hex(out, sizeof(out));
            printf("\n");
        } else if (!strcmp(argv[0], "sha")) {
            size_t n = unhex(argv[1], a);
            put_sha(a, n);
            printf("\n");
        } else if (!strcmp(argv[0], "nets")) {
            size_t n;
            unsigned char *p = read_file(argv[1], &n);
            printf("%d\n", wlan_nets_file_check(p, n));
        }
        fflush(stdout);
    }
    free(line);
    return 0;
}
"""


@pytest.fixture(scope="module")
def harness(tmp_path_factory):
    if shutil.which("cc") is None:
        pytest.skip("no C compiler")
    d = tmp_path_factory.mktemp("wlanfiles")
    (d / "h.c").write_text(HARNESS)
    exe = d / "h"
    subprocess.run(["cc", "-std=c11", "-Wall", "-Wextra", "-Werror", "-I", str(SRC),
                    str(d / "h.c"), str(SRC / "wlan_files.c"), str(SRC / "hv_cpio.c"),
                    str(SRC / "sha256.c"), "-o", str(exe)], check=True)

    def run(lines):
        out = subprocess.run([str(exe)], input="\n".join(lines) + "\n", capture_output=True,
                             text=True, check=True, timeout=300)
        return out.stdout
    return run


@pytest.fixture(scope="module")
def tree(tmp_path_factory):
    return wifi_fw_fixture.make_tree(str(tmp_path_factory.mktemp("macos-wifi")),
                                     wifi_fw_fixture.EXTRA_TREE)


def python_choice(root, chip, rev, board, otp, antenna, mac):
    """What run_uefi.py hands m1n1: (base, without_nvram, {kind: (name, sha)}, nvram)."""
    sel, notes, col = wifi_fw.select(root, chip, rev, board, otp, antenna)
    if "bin" not in sel:
        return None
    names = {}
    for n in notes:
        m = re.match(r"^(bin|txt|clm_blob|txcap_blob|sig): (\S+) <- ", n)
        if m:
            names[m.group(1)] = m.group(2)
    out = {}
    for kind in KINDS:
        if kind not in sel:
            out[kind] = ("-", "-")
            continue
        data = col.nvram[sel[kind].path] if kind == "txt" else Path(sel[kind].path).read_bytes()
        out[kind] = (names[kind], hashlib.sha256(data).hexdigest())
    nvram = None
    if "txt" in sel:
        try:
            nvram = (0, wifi_fw.nvram_blob(col.nvram[sel["txt"].path], mac).hex())
        except ValueError as e:
            nvram = (-2 if "multi-device" in str(e) else -1, "")
    base = names["bin"][len("brcmfmac"):].split("-pcie", 1)[0]
    return base, "txt" not in sel, out, nvram


def c_choice(text):
    lines = text.strip().split("\n")
    if lines == ["none"]:
        return None
    _, base, without = lines[0].split()
    out = {}
    for line in lines[1:6]:
        kind, name, sha = line.split()
        out[kind] = (name, sha)
    nvram = None
    if len(lines) > 6:
        parts = lines[6].split()
        nvram = (int(parts[1]), parts[2] if len(parts) > 2 else "")
    return base, without == "1", out, nvram


OTPS = [None, ("HRPN", "u", "7.5"), ("HRPN", "u", "9.9"), ("HRPN", "m", "1.1"),
        ("HRPN", "u", "1.0"), ("SPPR", "u", "1.0"), ("ZZZZ", "q", "0.1")]
ANTENNAS = [None, "X0", "X3", "X9"]
MACS = [None, bytes.fromhex("a1b2c3d4e5f6")]


def cases(chips, revs, boards):
    return itertools.product(chips, revs, boards, OTPS, ANTENNAS, MACS)


def compare(harness, tree, cpio_bytes, tmp_path, combos):
    cpio = tmp_path / "firmware.cpio"
    cpio.write_bytes(cpio_bytes)
    combos = list(combos)
    lines = [f"cpio {cpio}"]
    for chip, rev, board, otp, antenna, mac in combos:
        lines.append(f"sel {chip:x} {rev} {board} {','.join(otp) if otp else '-'} "
                     f"{antenna or '-'} {mac.hex() if mac else '-'}")
    out = harness(lines)
    blocks = re.split(r"\n(?=base |none)", out.strip())
    assert len(blocks) == len(combos)
    picked = set()
    for combo, block in zip(combos, blocks):
        chip, rev, board, otp, antenna, mac = combo
        otp_d = dict(zip(("module", "vendor", "version"), otp)) if otp else None
        want = python_choice(tree, chip, rev, board, otp_d, antenna, mac)
        assert c_choice(block) == want, combo
        if want:
            picked.add((want[0], want[2]["bin"][0], want[2]["txt"][0], want[3] and want[3][0]))
    return picked


def test_c_selection_matches_python_on_the_esp_cpio(harness, tree, tmp_path):
    """The owner's case: the cpio standalone_esp.py writes (chip 4388, board dnieper)."""
    files, members, _ = standalone_esp.make_files(tree)
    names = [n for n, _ in members]
    assert all(n.startswith("brcm/brcmfmac4388") and "apple,dnieper" in n for n in names)
    assert not any("other" in n or "4387" in n for n in names)
    picked = compare(harness, tree, files[standalone_esp.FIRMWARE_PATH], tmp_path,
                     cases([0x4388], [0, 1, 2, 3, 4, 5, 6, 7, 9, 15], [wifi_fw.BOARD_J613]))
    # the fixtures exercise every branch: each stepping, fallback to Linux's name, the
    # pruned names, NVRAM-less firmware, the multi-device refusal
    assert {p[0] for p in picked} >= {"4388c0", "4388c1", "4388c2", "4388b0"}
    assert any(p[2] == "-" for p in picked)
    assert any(p[3] == -2 for p in picked) and any(p[3] == 0 for p in picked)
    assert len({p[2] for p in picked}) >= 6


def test_c_selection_matches_python_for_other_chips_and_boards(harness, tree, tmp_path):
    members = standalone_esp.firmware_members(tree, chip="", board="")
    compare(harness, tree, standalone_esp.cpio_newc(members), tmp_path,
            cases([0x4387, 0x4388, 0x4378], [4, 6, 7], [wifi_fw.BOARD_J613, "apple,other"]))


def test_c_nvram_matches_python(harness):
    rnd = random.Random(613)
    alphabet = "ab=#\n \r\t\x00\x7f\xff09:RAWmacdevpthbor1_/"
    texts = [
        "a=1\nb=2\n", "boardrev=0x1234\nab=1\n", "boardrev=0x123\nab=1\n",
        "# header\nRAW1=80 32 fe\nmacaddr=00:90:4c:00:00:01\nbad key=1\n"
        "name=two words # trailing comment\n\r\nboardrev=0x1101\r\n",
        "macaddr=00:90:4c:00:00:01\n", "devpath0=pcie/1/1/\n0:x=1\n", "pcie/1=2\n",
        "", "# x\n", "=1\nk=\n", "k=v", "a=1\n" * 9000, "longkey=" + "v" * 70000 + "\n",
    ] + ["".join(rnd.choice(alphabet) for _ in range(rnd.randrange(1, 200)))
         for _ in range(400)]
    lines = []
    want = []
    for i, t in enumerate(texts):
        mac = bytes([i % 256, 1, 2, 3, 4, 5]) if i % 2 else None
        raw = t.encode("latin-1")
        lines.append(f"nv {raw.hex() or '-'} {mac.hex() if mac else '-'}")
        try:
            # run_uefi.py hands nvram_blob the processed text (ASCII); the C sees bytes
            want.append(f"0 {wifi_fw.nvram_blob(raw.decode('ascii', 'replace'), mac).hex()}")
        except ValueError as e:
            want.append("-2 " if "multi-device" in str(e) else "-1 ")
    got = harness(lines).split("\n")[:len(texts)]
    for t, g, w in zip(texts, got, want):
        assert g.strip() == w.strip(), repr(t[:80])


def seed_reference(sep, adt, salt):
    """The documented derivation (wlan_files.h): SHA-256 counter mode."""
    out = b""
    for i in range(8):
        out += hashlib.sha256(b"j613-wifi-seed" + struct.pack("<II", i, len(sep)) + sep +
                              struct.pack("<I", len(adt)) + adt + struct.pack("<Q", salt)).digest()
    return out


def test_c_seed_and_sha256_match_python(harness):
    rnd = random.Random(4388)
    lines, want = [], []
    for n in (0, 1, 55, 56, 63, 64, 65, 119, 120, 1000, 4097):
        data = bytes(rnd.randrange(256) for _ in range(n))
        lines.append(f"sha {data.hex() or '-'}")
        want.append(hashlib.sha256(data).hexdigest())
    for sep_n, adt_n, salt in ((64, 64, 1), (0, 64, 2 ** 63 + 5), (64, 0, 0), (13, 7, 99)):
        sep = bytes(rnd.randrange(256) for _ in range(sep_n))
        adt = bytes(rnd.randrange(256) for _ in range(adt_n))
        lines.append(f"seed {sep.hex() or '-'} {adt.hex() or '-'} {salt}")
        want.append(seed_reference(sep, adt, salt).hex())
    assert harness(lines).split() == want


def test_networks_file(harness, tmp_path):
    nets = [(b"HomeNet", "home-test-pass-1"), (b"Cafe 5G", "x" * 63),
            (b"Raw", "ab" * 32)]  # 64 hex digits: a raw PMK, no passphrase
    blob = wifi_net.pack_wlan_nets(nets)
    assert len(blob) == wifi_net.WLAN_NETS_SIZE == 1128
    variants = {"ok": blob, "short": blob[:-1], "long": blob + b"\0",
                "magic": b"XXXX" + blob[4:], "count9": blob[:4] + struct.pack("<I", 9) + blob[8:],
                "badnet": blob[:8] + b"\0" * 4 + blob[12:],
                "empty": struct.pack("<II", wifi_net.WLAN_NETS_MAGIC, 0) + bytes(1120)}
    lines = []
    for name, data in variants.items():
        (tmp_path / name).write_bytes(data)
        lines.append(f"nets {tmp_path / name}")
    out = harness(lines)
    assert out.split() == ["3", "-1", "-1", "-2", "-3", "2", "0"]
    assert "home-test-pass-1" not in out


def test_tool_writes_exactly_the_esp_files(tree, tmp_path, capsys):
    nets = tmp_path / "wifi-net"
    wifi_net.save(str(nets), "HomeNet", "home-test-pass-1")
    wifi_net.save(str(nets), "Office", "office-test-pass-2")
    out = tmp_path / "esp"
    assert standalone_esp.main([str(out), "--wifi-dir", tree, "--nets", str(nets)]) == 0
    printed = capsys.readouterr().out
    files = sorted(str(p.relative_to(out)) for p in out.rglob("*") if p.is_file())
    assert files == ["m1n1/wifi/firmware.cpio", "m1n1/wifi/networks.bin"]
    netsfile = out / "m1n1/wifi/networks.bin"
    assert stat.S_IMODE(netsfile.stat().st_mode) == 0o600
    assert netsfile.read_bytes() == wifi_net.pack_wlan_nets(wifi_net.load_all(str(nets)))
    assert "home-test-pass-1" not in printed and "office-test-pass-2" not in printed
    assert '"HomeNet", "Office"' in printed and "wifi=on" in printed
    # the cpio is plain newc that extract-tpmtfw.py's reader (and m1n1's hv_cpio.c) parse
    sys.path.insert(0, str(ROOT / "tools/j613"))
    import importlib.util
    spec = importlib.util.spec_from_file_location("extract_tpmtfw",
                                                  ROOT / "tools/j613/extract-tpmtfw.py")
    ex = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ex)
    members = dict(ex.cpio_newc_files((out / "m1n1/wifi/firmware.cpio").read_bytes()))
    assert members["brcm/brcmfmac4388c0-pcie.apple,dnieper.bin"] == b"FW-C0"
    assert members["brcm/brcmfmac4388c0-pcie.apple,dnieper-HRPN-u-7.5-X3.txt"] == \
        b"a=1\nboard=x3\n"

    # never into an existing tree (an ESP root), never without firmware
    assert standalone_esp.main([str(out), "--wifi-dir", tree, "--nets", str(nets)]) == 1
    assert "nothing written" in capsys.readouterr().out
    empty = tmp_path / "nofw"
    empty.mkdir()
    assert standalone_esp.main([str(tmp_path / "o2"), "--wifi-dir", str(empty)]) == 1
    assert not (tmp_path / "o2").exists()

    # firmware only
    out3 = tmp_path / "o3"
    assert standalone_esp.main([str(out3), "--wifi-dir", tree, "--no-networks"]) == 0
    assert [p.name for p in out3.rglob("*") if p.is_file()] == ["firmware.cpio"]
    assert "wifi=boot" in capsys.readouterr().out


def test_config_example_and_docs_name_the_files():
    example = (ROOT / "config/j613-standalone.conf.example").read_text()
    assert re.search(r"^wifi=off$", example, re.M)
    doc = (ROOT / "docs/J613-STANDALONE.md").read_text()
    c = (SRC / "hv_j613_wifi.c").read_text()
    for path in (standalone_esp.FIRMWARE_PATH, standalone_esp.NETWORKS_PATH):
        assert path in doc and f'"{path}"' in c
    assert f"({standalone_esp.CPIO_MAX // (1024 * 1024)}u * 1024u * 1024u)" in c
