"""`j613 usb hotplug`: switch wiring (scripts/j613 -> firmware/usb-hotplug -> run_uefi.py ->
m1n1 P_HV_USB_HOTPLUG_MODE), the `j613 input` verdict, and m1n1's host tests for the
hot-plug state machine and the ordered PHY + DWC3 register sequence."""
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
FIX = ROOT / "tests" / "fixtures" / "j613-input"
sys.path.insert(0, str(ROOT))

from tools.j613 import usb_hotplug  # noqa: E402


def test_mode_parsing():
    assert usb_hotplug.parse("on\n") == usb_hotplug.ON
    assert usb_hotplug.parse("") == usb_hotplug.ON  # a bare `touch firmware/usb-hotplug`
    assert usb_hotplug.parse("watch") == usb_hotplug.WATCH
    assert usb_hotplug.parse("off") == usb_hotplug.OFF
    with pytest.raises(ValueError):
        usb_hotplug.parse("yes please")


def test_mode_from_file_and_environment(tmp_path):
    assert usb_hotplug.mode_from({}, tmp_path) == usb_hotplug.OFF  # default: off
    (tmp_path / "usb-hotplug").write_text("watch\n")
    assert usb_hotplug.mode_from({}, tmp_path) == usb_hotplug.WATCH
    assert usb_hotplug.mode_from({"J613_USB_HOTPLUG": "1"}, tmp_path) == usb_hotplug.ON
    assert usb_hotplug.mode_from({"J613_USB_HOTPLUG": "0"}, tmp_path) == usb_hotplug.OFF


def _opcode(text, pattern):
    m = re.search(pattern, text)
    assert m, pattern
    return int(m.group(1), 16)


def test_proxy_opcode_matches_m1n1():
    if not (M1N1 / "src" / "proxy.h").exists():
        pytest.skip("m1n1_windows submodule not checked out")
    c = _opcode((M1N1 / "src" / "proxy.h").read_text(), r"P_HV_USB_HOTPLUG_MODE = (0x[0-9a-f]+),")
    py_src = (M1N1 / "proxyclient" / "m1n1" / "proxy.py").read_text()
    py = _opcode(py_src, r"P_HV_USB_HOTPLUG_MODE = (0x[0-9a-f]+)\n")
    assert c == py
    assert "def hv_usb_hotplug_mode(self, mode)" in py_src
    # the m1n1 handler exists and takes the mode as its first argument
    proxy_c = (M1N1 / "src" / "proxy.c").read_text()
    assert "case P_HV_USB_HOTPLUG_MODE:" in proxy_c
    assert "hv_usb_hotplug_set_mode(request->args[0])" in proxy_c


def test_run_uefi_asks_m1n1_only_when_switched_on():
    src = (ROOT / "run_uefi.py").read_text()
    assert "_usbhp.mode_from(os.environ" in src
    block = src[src.index("_usbhp_mode = _usbhp.mode_from"):]
    block = block[:block.index("\n\n")]
    assert "if _usbhp_mode:" in block and "p.hv_usb_hotplug_mode(_usbhp_mode)" in block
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


def test_j613_usb_hotplug_switch(helper):
    sw = helper.repo / "firmware" / "usb-hotplug"
    assert "USB hotplug: off" in helper.run("status").stdout
    assert helper.run("usb", "hotplug").returncode == 0
    assert sw.read_text().strip() == "on"
    assert usb_hotplug.mode_from({}, sw.parent) == usb_hotplug.ON
    assert "USB hotplug: on (experimental)" in helper.run("status").stdout
    assert helper.run("usb").stdout.strip() == "usb: hotplug on"
    assert helper.run("usb", "hotplug", "watch").returncode == 0
    assert usb_hotplug.mode_from({}, sw.parent) == usb_hotplug.WATCH
    bad = helper.run("usb", "hotplug", "maybe")
    assert bad.returncode != 0 and sw.read_text().strip() == "watch"
    # `usb reset` keeps working beside it; `usb normal` turns both off
    assert helper.run("usb", "reset").returncode == 0
    assert helper.run("usb", "normal").returncode == 0
    assert not sw.exists() and not (sw.parent / "usb-reset").exists()
    helper.run("usb", "hotplug", "on")
    assert helper.run("usb", "hotplug", "off").returncode == 0
    assert not sw.exists()
    assert "usb hotplug" in helper.run("help").stdout


def _verdict(name):
    return subprocess.run(["sh", str(ROOT / "scripts" / "j613-input.sh"), str(FIX / name)],
                          capture_output=True, text=True, check=True).stdout


def test_input_verdict_hotplug_ok():
    out = _verdict("usb-hotplug-ok.txt")
    assert "-- USB hot-plug (experimental, j613 usb hotplug)" in out
    assert "[ok]   port controller (hpm1) readable" in out
    assert "2 cable event(s):" in out and "#1 detach" in out and "#2 attach" in out
    assert "[ok]   Windows reset the controller 2 of 2 time(s)" in out
    assert "[ok]   attach OK: port connected 812 ms" in out
    assert "[ok]   detach OK: controller reset, no device" in out
    assert "Windows read USBSTS while asked: USBSTS hw=0x0 shown=0x1008" in out
    assert "USB hot-plug" in out and "[FAIL]" not in out.split("-- USB hot-plug")[1].split("--")[0]


def test_input_verdict_hotplug_windows_ignores_hce():
    out = _verdict("usb-hotplug-noreset.txt")
    assert "[FAIL] Windows never reset the controller after HCE (1 signal(s))" in out
    assert "Windows never read USBSTS while asked" in out
    assert "[FAIL] FAIL: Windows did not reset the controller within 10000 ms" in out


def test_input_verdict_without_hotplug_has_no_section():
    assert "USB hot-plug" not in _verdict("success.txt")


@pytest.mark.skipif(shutil.which(os.environ.get("CC", "cc")) is None, reason="no host C compiler")
def test_m1n1_host_tests_for_hotplug_and_reset_sequence():
    script = M1N1 / "tests" / "run_host_tests.sh"
    if not script.exists():
        pytest.skip("m1n1_windows submodule not checked out")
    r = subprocess.run(["sh", str(script), "usb_hotplug_test", "usb_guest_reset_seq_test"],
                       cwd=M1N1, capture_output=True, text=True, timeout=300)
    assert r.returncode == 0, r.stdout + r.stderr
    assert "usb_hotplug_test: ok" in r.stdout and "usb_guest_reset_seq_test: ok" in r.stdout
