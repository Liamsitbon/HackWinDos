# SPDX-License-Identifier: MIT
"""Fake macOS Wi-Fi firmware folders (/usr/share/firmware/wifi layout) shared by the host
tests of the Python selection (tests/test_wifi_fw.py) and of its C port for the standalone
boot (tests/test_j613_standalone_wifi.py)."""
import os

# The tree test_wifi_fw.py has always used (its pruning asserts depend on exactly this).
BASE_TREE = {
    "j613-wifi-info.txt": b"== model\nMac15,12\n",
    "C-4388__s-C0/dnieper.trx": b"FW-C0",
    "C-4388__s-C0/dnieper.clmb": b"CLM",
    "C-4388__s-C0/dnieper-X0.txcb": b"TXCAP-X0",
    "C-4388__s-C0/P-dnieper-X0_M-HRPN_V-u__m-7.5.txt": b"a=1\nboard=x0\n",
    "C-4388__s-C0/P-dnieper-X3_M-HRPN_V-u__m-7.5.txt": b"a=1\nboard=x3\n",
    "C-4388__s-C0/P-dnieper-X0_M-HRPN_V-m__m-1.1.txt": b"a=1\nboard=murata\n",
    "C-4388__s-C0/P-other-X0_M-ABCD_V-u__m-1.0.txt": b"a=1\nboard=other\n",
    "C-4388__s-C0/other.trx": b"FW-OTHER",
    "C-4388__s-C0/perf/dnieper.trx": b"PERF",
    "C-4388__s-C0/java_gen.trx": b"GEN",
    "C-4388__s-C2/dnieper.trx": b"FW-C2",
    "C-4388__s-C2/P-dnieper-X0_M-HRPN_V-u__m-7.5.txt": b"a=1\nboard=c2\n",
}

# More of what a real macOS folder has: per-antenna txcaps that do not prune, signatures,
# a stepping with firmware but no NVRAM, version-specific NVRAMs, MAC/RAW1/comment lines,
# a multi-device NVRAM, another board and another chip.
EXTRA_TREE = dict(BASE_TREE, **{
    "C-4388__s-C0/dnieper-X3.txcb": b"TXCAP-X3",
    "C-4388__s-C0/dnieper.sig": b"SIG-C0",
    "C-4388__s-C0/P-dnieper-X0_M-HRPN_V-u__m-9.9.txt":
        b"# v9.9\nRAW1=80 32 fe\nmacaddr=00:90:4c:00:00:01\nname=two words # c\n\r\nb=2\n",
    "C-4388__s-C0/P-dnieper-X3_M-HRPN_V-u__m-9.9.txt": b"boardrev=0x1101\nx=3\n",
    "C-4388__s-C0/P-dnieper-X0_M-SPPR_V-u__m-1.0.txt": b"devpath0=pcie/1/1/\n0:x=1\n",
    "C-4388__s-C1/dnieper.trx": b"FW-C1",
    "C-4388__s-C1/dnieper.clmb": b"CLM-C1",
    "C-4388__s-C2/dnieper.clmb": b"CLM-C2",
    "C-4388__s-C2/dnieper.sig": b"SIG-C2",
    "C-4388__s-C2/P-dnieper-X3_M-HRPN_V-u__m-7.5.txt": b"a=1\nboard=c2x3\n",
    "C-4388__s-C2/P-dnieper-X0_M-HRPN_V-m__m-1.1.txt": b"a=1\nboard=c2murata\n",
    "C-4388__s-B0/dnieper.trx": b"FW-B0",
    "C-4388__s-B0/P-dnieper-X0_M-HRPN_V-u__m-7.5.txt": b"a=1\nboard=b0\n",
    "C-4387__s-C2/dnieper.trx": b"FW-4387",
    "C-4387__s-C2/P-dnieper-X0_M-HRPN_V-u__m-7.5.txt": b"a=1\nboard=4387\n",
    "C-4388__s-C0/._dnieper.trx": b"APPLEDOUBLE",
})


def make_tree(root, tree=BASE_TREE):
    for rel, data in tree.items():
        path = os.path.join(root, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "wb") as f:
            f.write(data)
    return root
