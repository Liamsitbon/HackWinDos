"""`j613 lid`: lid switch + power button for Windows on the J613.

Switch wiring (scripts/j613 -> firmware/lid -> run_uefi.py -> m1n1 P_HV_LID_MODE), the DSDT
contract with m1n1 (LIDR register block on the AVHD page, LID0/PWRB/LGED gated on the "LIDS"
magic, GED vINTID), the `j613 input` verdict, and m1n1's host test of the state machine
(tests/lid_proto_test.c). docs/J613-LID.md.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
M1N1 = ROOT / "m1n1_windows"
SRC = M1N1 / "src"
DSDT = ROOT / "mu/Platform/MacBookAirM3J613Pkg/AcpiTables/DSDT.asl"
FIX = ROOT / "tests" / "fixtures" / "j613-input"
sys.path.insert(0, str(ROOT))

from tools.j613 import lid  # noqa: E402

needs_m1n1 = pytest.mark.skipif(not (SRC / "lid_proto.h").exists(),
                                reason="m1n1_windows submodule not checked out")
needs_mu = pytest.mark.skipif(not DSDT.exists(), reason="mu submodule not checked out")


def _define(path, name):
    """A plain number, or (1u << n)."""
    text = path.read_text()
    m = re.search(rf"#define\s+{name}\s+\(1u << (\d+)\)", text)
    if m:
        return 1 << int(m.group(1))
    m = re.search(rf"#define\s+{name}\s+(0x[0-9A-Fa-f]+|\d+)[uUlL]*\b", text)
    assert m, f"{name} not found in {path}"
    return int(m.group(1), 0)


def _device(asl, name):
    start = asl.index(f"Device({name})")
    depth = 0
    for i in range(asl.index("{", start), len(asl)):
        depth += {"{": 1, "}": -1}.get(asl[i], 0)
        if depth == 0:
            return asl[start:i + 1]
    raise AssertionError(name)


def _method(asl, name):
    start = asl.index(f"Method({name}")
    depth = 0
    for i in range(asl.index("{", start), len(asl)):
        depth += {"{": 1, "}": -1}.get(asl[i], 0)
        if depth == 0:
            return asl[start:i + 1]
    raise AssertionError(name)


# --- switch ---------------------------------------------------------------------------

def test_mode_parsing():
    assert lid.parse("on\n") == lid.ON
    assert lid.parse("") == lid.ON  # a bare `touch firmware/lid`
    assert lid.parse("poll") == lid.POLL
    assert lid.parse("off") == lid.OFF
    with pytest.raises(ValueError):
        lid.parse("sometimes")


def test_mode_from_file_and_environment(tmp_path):
    assert lid.mode_from({}, tmp_path) == lid.OFF  # default: off
    (tmp_path / "lid").write_text("poll\n")
    assert lid.mode_from({}, tmp_path) == lid.POLL
    assert lid.mode_from({"J613_LID": "1"}, tmp_path) == lid.ON
    assert lid.mode_from({"J613_LID": "0"}, tmp_path) == lid.OFF


def _opcode(text, pattern):
    m = re.search(pattern, text)
    assert m, pattern
    return int(m.group(1), 16)


@needs_m1n1
def test_proxy_opcode_matches_m1n1():
    proxy_h = (SRC / "proxy.h").read_text()
    c = _opcode(proxy_h, r"P_HV_LID_MODE = (0x[0-9a-f]+),")
    assert c == 0xc25  # assigned to this feature
    assert len(re.findall(r"= 0xc25\b", proxy_h)) == 1
    py_src = (M1N1 / "proxyclient" / "m1n1" / "proxy.py").read_text()
    assert _opcode(py_src, r"P_HV_LID_MODE = (0x[0-9a-f]+)\n") == c
    assert "def hv_lid_mode(self, mode)" in py_src
    proxy_c = (SRC / "proxy.c").read_text()
    assert "case P_HV_LID_MODE:" in proxy_c
    assert "hv_lid_set_mode(request->args[0])" in proxy_c
    # modes agree between host and m1n1
    lid_h = SRC / "hv_lid.h"
    assert (_define(lid_h, "HV_LID_OFF"), _define(lid_h, "HV_LID_EVENTS"),
            _define(lid_h, "HV_LID_POLL")) == (lid.OFF, lid.ON, lid.POLL)


@needs_m1n1
def test_m1n1_wiring():
    assert "hv_lid_poll();" in (SRC / "hv.c").read_text()
    dchid = (SRC / "hv_dchid.c").read_text()
    assert "hv_lid_reg(off - DCHID_LID_BASE)" in dchid
    mk = (M1N1 / "Makefile").read_text()
    assert "hv_lid.o" in mk and "lid_proto.o" in mk
    # AppleMtpInput checks VERSION: the lid block must not change it
    assert _define(SRC / "hv_dchid.h", "HV_AVHD_VERSION") == 2


def test_run_uefi_asks_m1n1_only_when_switched_on():
    src = (ROOT / "run_uefi.py").read_text()
    assert "_lid.mode_from(os.environ" in src
    block = src[src.index("_lid_mode = _lid.mode_from"):]
    block = block[:block.index("\n\n")]
    assert "if _lid_mode:" in block and "p.hv_lid_mode(_lid_mode)" in block
    # an old m1n1 without the opcode must not stop the run
    assert "except Exception" in block


class _Helper:
    def __init__(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.repo = self.tmp / "repo"
        (self.repo / "scripts").mkdir(parents=True)
        (self.repo / "tools" / "j613").mkdir(parents=True)
        shutil.copy2(ROOT / "scripts" / "j613", self.repo / "scripts" / "j613")
        shutil.copy2(ROOT / "tools" / "j613" / "wifi_net.py", self.repo / "tools" / "j613")
        bin_dir = self.tmp / "bin"
        bin_dir.mkdir()
        (bin_dir / "pgrep").write_text("#!/bin/sh\nexit 1\n")
        (bin_dir / "pgrep").chmod(0o755)
        self.env = dict(os.environ, HOME=str(self.tmp), PATH=f"{bin_dir}:{os.environ['PATH']}")

    def run(self, *args):
        return subprocess.run(["sh", str(self.repo / "scripts" / "j613"), *args], cwd=self.repo,
                              env=self.env, capture_output=True, text=True, timeout=30)


@pytest.fixture
def helper():
    h = _Helper()
    yield h
    shutil.rmtree(h.tmp, ignore_errors=True)


def test_j613_lid_switch(helper):
    sw = helper.repo / "firmware" / "lid"
    assert "lid        : off" in helper.run("status").stdout
    assert helper.run("lid").stdout.strip() == "lid: off"
    r = helper.run("lid", "on")
    assert r.returncode == 0 and "Do nothing" in r.stdout
    assert sw.read_text().strip() == "on"
    assert lid.mode_from({}, sw.parent) == lid.ON
    assert "lid        : on (experimental)" in helper.run("status").stdout
    assert helper.run("lid").stdout.strip() == "lid: on"
    assert helper.run("lid", "poll").returncode == 0
    assert lid.mode_from({}, sw.parent) == lid.POLL
    bad = helper.run("lid", "maybe")
    assert bad.returncode != 0 and sw.read_text().strip() == "poll"
    assert helper.run("lid", "off").returncode == 0
    assert not sw.exists()
    assert lid.mode_from({}, sw.parent) == lid.OFF
    assert "j613 lid on|poll|off" in helper.run("help").stdout


# --- DSDT contract --------------------------------------------------------------------

@needs_m1n1
@needs_mu
def test_lid_region_is_the_m1n1_register_block():
    asl = DSDT.read_text()
    proto = (SRC / "lid_proto.h").read_text()
    ipa = _define(SRC / "hv_dchid.h", "HV_AVHD_IPA")
    base = _define(SRC / "lid_proto.h", "DCHID_LID_BASE")
    enum = proto[proto.index("DCHID_LID_MAG,"):proto.index("DCHID_LID_NREGS")]
    names = re.findall(r"(DCHID_LID_\w+)\s*,", enum)
    assert names == ["DCHID_LID_MAG", "DCHID_LID_FLG", "DCHID_LID_EVT", "DCHID_LID_LCNT",
                     "DCHID_LID_PCNT", "DCHID_LID_SRC"]

    m = re.search(r"OperationRegion\(LIDR, SystemMemory, (0x[0-9A-Fa-f]+), (0x[0-9A-Fa-f]+)\)", asl)
    assert m and int(m.group(1), 16) == ipa + base and int(m.group(2), 16) == 4 * len(names)
    field = asl[asl.index("Field(LIDR"):]
    field = field[:field.index("}")]
    assert re.findall(r"^\s*(\w{4}), 32,", field, re.M) == ["LMAG", "LFLG", "LEVT", "LCNT",
                                                            "PCNT", "LSRC"]
    # inside the AVHD page, clear of the battery block and the descriptor window
    batt = _define(SRC / "dchid_proto.h", "DCHID_BATT_BASE")
    bproto = (SRC / "dchid_proto.h").read_text()
    benum = bproto[bproto.index("DCHID_BATT_MAG,"):bproto.index("DCHID_BATT_NREGS")]
    assert batt + 4 * len(re.findall(r"DCHID_BATT_\w+\s*,", benum)) <= base
    assert base + 4 * len(names) <= 0x400


@needs_m1n1
@needs_mu
def test_flag_bits_match_m1n1():
    asl = DSDT.read_text()
    h = SRC / "lid_proto.h"
    assert _define(h, "DCHID_LID_F_LID_PRESENT") == 1 << 0
    assert _define(h, "DCHID_LID_F_LID_OPEN") == 1 << 1
    assert _define(h, "DCHID_LID_F_BTN_PRESENT") == 1 << 2
    assert _define(h, "DCHID_LID_EVT_LID") == 1 << 0
    assert _define(h, "DCHID_LID_EVT_BTN") == 1 << 1
    assert "Return (LFLG & 1)" in _method(asl, "LIDP")
    assert "Return ((LFLG >> 2) & 1)" in _method(asl, "PWBP")
    assert "Return ((LFLG >> 1) & 1)" in _method(_device(asl, "LID0"), "_LID")
    evt = _method(_device(asl, "LGED"), "_EVT")
    assert "Local0 = LEVT" in evt and evt.count("LEVT") == 1  # read once: read-to-clear
    assert "If ((Local0 & 1) && LIDP())" in evt and "Notify(\\_SB.LID0, 0x80)" in evt
    assert "If ((Local0 & 2) && PWBP())" in evt and "Notify(\\_SB.PWRB, 0x80)" in evt


@needs_m1n1
@needs_mu
def test_devices_need_the_lids_magic():
    """Off (`j613 lid off`, or an m1n1 without it) reads 0: Windows must see no lid and no
    power button. A stray bit 0 from anything else at the AVHD IPA must not invent one."""
    asl = DSDT.read_text()
    magic = _define(SRC / "lid_proto.h", "DCHID_LID_MAGIC")
    assert magic.to_bytes(4, "little") == b"LIDS"
    for method in ("LIDP", "PWBP"):
        body = _method(asl, method)
        assert f"If (LMAG != 0x{magic:08X})" in body and "Return (Zero)" in body
        assert body.index("LMAG") < body.index("LFLG")
    want = {"LID0": "If (LIDP())", "PWRB": "If (PWBP())", "LGED": "If (LIDP() | PWBP())"}
    for name, gate in want.items():
        sta = _method(_device(asl, name), "_STA")
        assert gate in sta and "Return (Zero)" in sta and "LFLG" not in sta, name
        assert "Name(_STA" not in _device(asl, name)


@needs_m1n1
@needs_mu
def test_ids_and_interrupt():
    asl = DSDT.read_text()
    assert 'Name(_HID, EisaId("PNP0C0D"))' in _device(asl, "LID0")  # ACPI 6.5 9.4
    assert 'Name(_HID, EisaId("PNP0C0C"))' in _device(asl, "PWRB")  # ACPI 6.5 4.8.2.2.1.2
    ged = _device(asl, "LGED")
    assert 'Name(_HID, "ACPI0013")' in ged
    vintid = _define(SRC / "hv_irq_routes.h", "HV_IRQ_SYNTHETIC_LID_VINTID")
    irqs = re.findall(r"Interrupt\(ResourceConsumer, Edge, ActiveHigh, Exclusive\) \{ (\d+) \}", ged)
    assert irqs == [str(vintid)]
    # its own vINTID: not the AVHD, battery, NVMe or Wi-Fi one, used once in the DSDT
    routes = SRC / "hv_irq_routes.h"
    others = {_define(routes, n) for n in ("HV_IRQ_SYNTHETIC_NVME_VINTID",
                                           "HV_IRQ_SYNTHETIC_AVHD_VINTID",
                                           "HV_IRQ_SYNTHETIC_BATT_VINTID",
                                           "HV_IRQ_SYNTHETIC_VNET_VINTID")}
    assert vintid not in others
    assert len(re.findall(rf"\{{ {vintid} \}}", asl)) == 1
    # the battery GED keeps _UID 1; this one must differ
    assert "Name(_UID, 2)" in ged and "Name(_UID, One)" in _device(asl, "BGED")
    # HV-reduced ACPI: the FADT says "power button as control method device"
    fadt = (ROOT / "mu/Platform/MacBookAirFamilyPkg/AcpiTables/FADT.aslc").read_text()
    assert "PWR_BUTTON" in fadt and "HW_REDUCED_ACPI" in fadt
    # no wake: the platform has no sleep state
    for name in ("LID0", "PWRB"):
        assert "_PRW" not in _device(asl, name)


@needs_m1n1
def test_irq_route_reserves_the_lid_vintid():
    c = (SRC / "hv_irq_routes.c").read_text()
    assert c.count("HV_IRQ_SYNTHETIC_LID_VINTID") == 2  # resolve_incoming + register


@needs_mu
@pytest.mark.skipif(shutil.which("iasl") is None, reason="iasl (acpica-tools) not installed")
def test_dsdt_compiles_with_the_lid_devices(tmp_path):
    src = "".join(l for l in DSDT.read_text().splitlines(True) if not l.startswith("#include"))
    (tmp_path / "DSDT.asl").write_text(src)
    res = subprocess.run(["iasl", "-vw", "3133", "DSDT.asl"], cwd=tmp_path,
                         capture_output=True, text=True)
    out = res.stdout + res.stderr
    assert res.returncode == 0 and "0 Errors, 0 Warnings" in out, out
    subprocess.run(["iasl", "-d", "DSDT.aml"], cwd=tmp_path, capture_output=True, text=True)
    dsl = (tmp_path / "DSDT.dsl").read_text()
    for name, hid in (("LID0", 'EisaId ("PNP0C0D")'), ("PWRB", 'EisaId ("PNP0C0C")'),
                      ("LGED", '"ACPI0013"')):
        dev = dsl[dsl.index(f"Device ({name})"):]
        assert hid in dev[:200], name
    assert "OperationRegion (LIDR, SystemMemory, 0x0000005300000180, 0x18)" in dsl


# --- verdict ---------------------------------------------------------------------------

def _verdict(name):
    return subprocess.run(["sh", str(ROOT / "scripts" / "j613-input.sh"), str(FIX / name)],
                          capture_output=True, text=True, check=True).stdout


def _section(out):
    sec = out.split("-- lid switch + power button")[1]
    return sec[:sec.index("\n--")]


def test_input_verdict_events_ok():
    sec = _section(_verdict("lid.txt"))
    assert "[ok]   m1n1 reads the lid (MSLD): MSLD ok 0x0 (lid open)" in sec
    assert "[ok]   Windows found the devices" in sec
    assert "[ok]   Windows connected the event interrupt (GED LGED)" in sec
    assert "3 lid/button change(s):" in sec and "lid closed (SMC event 0x72030100)" in sec
    assert "[ok]   SMC events arrive (3)" in sec
    assert "[ok]   Windows took 3 event batch(es)" in sec
    assert "1 other SMC event(s) ignored (first: 0x71010000)" in sec
    assert "[FAIL]" not in sec


def test_input_verdict_no_events():
    sec = _section(_verdict("lid-noevents.txt"))
    assert "[FAIL] SMC events not enabled: NTAP write failed" in sec
    assert "[FAIL] Windows never connected the lid/button event interrupt" in sec
    assert "no SMC event seen" in sec
    assert "[FAIL] Windows never read the events" in sec


def test_input_verdict_without_lid_has_no_section():
    assert "lid switch + power button" not in _verdict("success.txt")


@pytest.mark.skipif(shutil.which(os.environ.get("CC", "cc")) is None, reason="no host C compiler")
@needs_m1n1
def test_m1n1_host_test_for_the_lid_state_machine():
    r = subprocess.run(["sh", str(M1N1 / "tests" / "run_host_tests.sh"), "lid_proto_test",
                        "hv_irq_routes_test"], cwd=M1N1, capture_output=True, text=True, timeout=300)
    assert r.returncode == 0, r.stdout + r.stderr
    assert "lid_proto_test: ok" in r.stdout and "hv_irq_routes_test: ok" in r.stdout
