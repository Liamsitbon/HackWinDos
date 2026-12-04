"""J613 standalone: the C guest-ADT edits equal the assisted Python ones byte for byte.

Assisted mode edits the guest ADT in proxyclient (HV.setup_adt(), HV.load_raw()) and
run_uefi.py (`j613 mtp off` -> /chosen wom-avhd-off, `j613 clock` -> /chosen
wom-wall-clock, set last). The standalone runtime does the
same in C (m1n1_windows/src/hv_j613_plan.c on hv_adt_edit.c), because m1n1's Rust
adt_setprop() only edits the host ADT. This builds one ADT, runs both, and compares.
"""
import shutil
import struct
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "m1n1_windows/src"
PROXYCLIENT = ROOT / "m1n1_windows/proxyclient"

GUEST = {
    "TrustCache": (0x10051100000, 0x8000),
    "SEPFW": (0x10052E94000, 0x500000),
    "DeviceTree": (0x10051000000, 0x100000),
    "BootArgs": (0x100533E8000, 0x4000),
    "preoslog": (0x10053394000, 0x54000),
    "Kernel_mach__header": (0x100510B4000, 0),
}


def _prop(name, value):
    pad = (-len(value)) % 4
    return name.encode().ljust(32, b"\0") + struct.pack("<I", len(value)) + value + b"\0" * pad


def _node(name, props, children=()):
    props = [("name", name.encode() + b"\0")] + list(props)
    out = struct.pack("<II", len(props), len(children))
    out += b"".join(_prop(k, v) for k, v in props)
    return out + b"".join(children)


def _s(text):
    return text.encode() + b"\0"


def _region(base, size):
    return struct.pack("<QQ", base, size)


def build_adt():
    ranges = bytes(range(96))
    memory_map = _node("memory-map", [
        ("SEPFW", _region(0x10003000000, 0x500000)),
        ("TrustCache", _region(0x10002000000, 0x8000)),
        ("DeviceTree", _region(0x10001000000, 0x6c000)),
        ("BootArgs", _region(0x10000ff0000, 0x4000)),
        ("preoslog", _region(0x10004000000, 0x54000)),
        ("Kernel-mach_header", _region(0x10005000000, 0)),  # proxyclient: Kernel_mach__header
    ])
    arm_io = _node("arm-io", [("compatible", _s("arm-io,t8122"))], [
        _node("dart-usb0", []),
        _node("atc-phy0", []),
        _node("usb-drd0", [("compatible", _s("usb-drd,t8122"))]),
        _node("usb-drd1", []),
        _node("acio0", [("segment-names", _s("__TEXT;__OS_LOG")),
                        ("segment-ranges", ranges[:64])]),
        _node("ans", [("segment-names", _s("__TEXT;__OS_LOG;__DATA")),
                      ("segment-ranges", ranges)],
              [_node("iop-ans-nub", [("segment-names", _s("__OS_LOG;__TEXT")),
                                     ("segment-ranges", ranges[:64])])]),
        _node("i2c0", [], [_node("hpmBusManager", [], [_node("hpm0", []), _node("hpm1", [])])]),
        _node("atc0-dpxbar", []),
    ])
    root = _node("device-tree", [("compatible", _s("J613AP"))], [
        _node("chosen", [("dram-base", struct.pack("<Q", 0x10000000000))], [memory_map]),
        _node("product", [("product-name", _s("MacBook Air (13-inch, M3, 2024)")),
                          ("product-description", _s("MacBook Air with M3")),
                          ("product-soc-name", _s("Apple M3"))]),
        arm_io,
        _node("cpus", [], [_node("cpu0", [("state", _s("running"))])]),
    ])
    return root


def python_edit(blob, hide_avhd, wall=None):
    sys.path.insert(0, str(PROXYCLIENT))
    try:
        from m1n1.adt import ADTNode, ADTNodeStruct
        from m1n1.hv import HV
        from m1n1.proxy import IODEV
    finally:
        sys.path.remove(str(PROXYCLIENT))

    adt = ADTNode(ADTNodeStruct.parse(blob))  # load_adt() minus pmgr_init()
    hv = HV.__new__(HV)  # setup_adt() only needs these attributes
    hv.adt, hv.iodev, hv.wdt_cpu, hv.smp = adt, IODEV.USB0, None, True
    HV.setup_adt(hv)

    mm = adt["chosen"]["memory-map"]
    for name, value in GUEST.items():
        setattr(mm, name, value)

    def remove_oslog(node):  # HV.load_raw()
        names = node.segment_names.split(";")
        try:
            idx = names.index("__OS_LOG")
        except ValueError:
            return
        names = names[:idx] + names[idx + 1:]
        node.segment_names = ";".join(names)
        node.segment_ranges = node.segment_ranges[:idx * 32] + node.segment_ranges[32 + idx * 32:]

    for node in adt["/arm-io"]:
        if hasattr(node, "segment_names"):
            remove_oslog(node)
        for nub in node:
            if hasattr(nub, "segment_names"):
                remove_oslog(nub)
    if hide_avhd:  # run_uefi.py `j613 mtp off`
        adt["chosen"].wom_avhd_off = b"\x01\x00\x00\x00"
    if wall is not None:  # run_uefi.py guest clock, right before hv.start()
        adt["chosen"].wom_wall_clock = struct.pack("<QQ", *wall)
    return adt.build()


HARNESS = r"""
#include <stdio.h>
#include <stdlib.h>
#include "hv_j613_plan.h"
#include "hv_j613_rtc.h"
int main(int argc, char **argv) {
    static unsigned char buf[1 << 16];
    if (argc != 4 && argc != 6)
        return 1;
    FILE *f = fopen(argv[1], "rb");
    size_t n = fread(buf, 1, sizeof(buf), f);
    fclose(f);
    struct hv_adt_edit ed;
    struct hv_j613_adt_result r;
    struct hv_j613_adt_plan plan = {
        .trust_cache = {0x10051100000ULL, 0x8000}, .sepfw = {0x10052E94000ULL, 0x500000},
        .device_tree = {0x10051000000ULL, 0x100000}, .boot_args = {0x100533E8000ULL, 0x4000},
        .preoslog = {0x10053394000ULL, 0x54000}, .kernel_header = {0x100510B4000ULL, 0},
        .usb_index = 0, .hide_avhd = argv[3][0] == '1',
    };
    if (!hv_adt_edit_init(&ed, buf, (uint32_t)n, (uint32_t)((n + 0x3fff) & ~0x3fffu)) ||
        !hv_j613_edit_guest_adt(&ed, &plan, &r))
        return 2;
    if (argc == 6) { /* hv_autonomous_runtime_j613.c: the wall clock after the plan */
        struct hv_j613_wall_clock w = {strtoull(argv[4], NULL, 0), strtoull(argv[5], NULL, 0), 0};
        if (!hv_j613_adt_set_wall_clock(&ed, &w))
            return 3;
    }
    f = fopen(argv[2], "wb");
    fwrite(buf, 1, ed.size, f);
    fclose(f);
    printf("%u %u %d %d\n", r.removed_nodes, r.oslog_removed, r.product_renamed, r.avhd_hidden);
    return 0;
}
"""


@pytest.fixture(scope="module")
def harness(tmp_path_factory):
    if shutil.which("cc") is None:
        pytest.skip("no C compiler")
    d = tmp_path_factory.mktemp("adt")
    (d / "h.c").write_text(HARNESS)
    exe = d / "h"
    subprocess.run(["cc", "-std=c11", "-Wall", "-Wextra", "-Werror",
                    "-DHV_LAUNCH_J313_HOST_TEST", "-DHV_IRQ_ROUTES_HOST_TEST", "-I", str(SRC),
                    str(d / "h.c"), str(SRC / "hv_j613_plan.c"), str(SRC / "hv_adt_edit.c"),
                    str(SRC / "hv_j613_rtc.c"), "-o", str(exe)], check=True)
    return exe


@pytest.mark.parametrize("hide_avhd", [False, True])
def test_c_guest_adt_equals_assisted_python(harness, tmp_path, hide_avhd):
    blob = build_adt()
    src, out = tmp_path / "in.adt", tmp_path / "out.adt"
    src.write_bytes(blob)
    res = subprocess.run([str(harness), str(src), str(out), "1" if hide_avhd else "0"],
                         capture_output=True, text=True, check=True)
    removed, oslog, renamed, hidden = map(int, res.stdout.split())
    # usb-drd0, atc-phy0, dart-usb0, acio0, hpm0, atc0-dpxbar; acio0 carried one __OS_LOG
    assert (removed, oslog, renamed, hidden) == (6, 2, 1, int(hide_avhd))
    assert out.read_bytes() == python_edit(blob, hide_avhd)


@pytest.mark.parametrize("hide_avhd", [False, True])
def test_wall_clock_equals_run_uefi(harness, tmp_path, hide_avhd):
    """Standalone clock=on/fixed: the same /chosen wom-wall-clock bytes run_uefi.py adds."""
    blob = build_adt()
    src, out = tmp_path / "in.adt", tmp_path / "out.adt"
    src.write_bytes(blob)
    wall = (1796000000 + 3600, 0x1234_5678_9ABC)
    subprocess.run([str(harness), str(src), str(out), "1" if hide_avhd else "0",
                    str(wall[0]), str(wall[1])], capture_output=True, text=True, check=True)
    assert out.read_bytes() == python_edit(blob, hide_avhd, wall)
    i = out.read_bytes().index(b"wom-wall-clock\0")
    assert struct.unpack("<IQQ", out.read_bytes()[i + 32:i + 52]) == (16,) + wall
