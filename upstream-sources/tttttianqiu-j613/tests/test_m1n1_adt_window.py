"""m1n1 hv_start() must not map its EL2 ADT into the guest over the J613 AVHD page.

On T8122 the EL2 ADT window (smp.h ADT_EL2_42_BIT) and the AVHD hook (hv_dchid.h
HV_AVHD_IPA) are the same IPA. hv_start() maps the ADT after hv_dchid_init() hooked the
page, and hv_map_hw() replaces the hook: AppleMtpInput then reads ADT bytes instead of
'AVHD' (Code 10) and the DSDT battery region reads ADT bytes too. hv_start() now asks
hv_adt_window.h first; this checks the call is there, guards the ADT map, and that the
real constants make the check refuse on T8122.
"""
import re
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "m1n1_windows/src"


def _define(name, header):
    m = re.search(rf"#define\s+{name}\s+(0x[0-9A-Fa-f]+|\d+)U?L*\b", (SRC / header).read_text())
    assert m, f"{name} not in {header}"
    return int(m.group(1), 0)


def test_hv_start_guards_the_el2_adt_map():
    hv = (SRC / "hv.c").read_text()
    body = hv[hv.index("void hv_start("):]
    body = body[:body.index("\n}\n")]
    maps = [m.start() for m in re.finditer(r"hv_map_hw\(adt_base", body)]
    assert len(maps) == 1
    guard = body.rfind("if (hv_el2_adt_guest_map_ok(adt_base, adt_size, HV_AVHD_IPA, avhd_size))",
                       0, maps[0])
    assert guard != -1 and body[guard:maps[0]].count(";") == 0  # the map is the if's body
    assert re.search(r"avhd_size = chip_id == T8122 \? HV_AVHD_SIZE : 0;", body)
    # the hook is installed before the ADT map is considered
    assert body.index("hv_dchid_init()") < guard
    dchid = (SRC / "hv_dchid.c").read_text()
    assert "hv_map_hook(HV_AVHD_IPA, avhd_hook, HV_AVHD_SIZE)" in dchid


@pytest.mark.skipif(shutil.which("cc") is None, reason="no C compiler")
def test_el2_adt_window_refuses_the_avhd_page_with_the_real_constants(tmp_path):
    adt42 = _define("ADT_EL2_42_BIT", "smp.h")
    avhd, size = _define("HV_AVHD_IPA", "hv_dchid.h"), _define("HV_AVHD_SIZE", "hv_dchid.h")
    assert size >= 0x1000
    prog = tmp_path / "t.c"
    prog.write_text(
        '#include "hv_adt_window.h"\n'
        "int main(void) {\n"
        # T8122 (AVHD reserved): refused for any ADT size; other chips (size 0): mapped
        f"  for (u64 s = 0x4000; s <= (64ull << 20); s += 0x4000)\n"
        f"    if (hv_el2_adt_guest_map_ok({adt42:#x}ull, s, {avhd:#x}ull, {size:#x}ull)) return 1;\n"
        f"  return !hv_el2_adt_guest_map_ok({adt42:#x}ull, 0x100000, {avhd:#x}ull, 0);\n"
        "}\n")
    exe = tmp_path / "t"
    subprocess.run(["cc", "-std=c11", "-Wall", "-Wextra", "-Werror", "-DHV_ADT_WINDOW_HOST_TEST",
                    "-I", str(SRC), str(prog), "-o", str(exe)], check=True)
    assert subprocess.run([str(exe)]).returncode == 0
