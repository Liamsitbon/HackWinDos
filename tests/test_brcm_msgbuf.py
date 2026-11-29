"""Builds and runs the host C test of the J613 Wi-Fi driver (brcm_msgbuf.c, brcm_fwil.c,
brcm_conn.c) against a simulated BCM4388 dongle and a set of simulated access points: rings,
ioctls, dongle init, WPA2/WPA3 joins, escan, saved networks, reconnects, flowring races,
TX/RX."""
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "m1n1_windows/src"

# the fake test passwords of tests/c/test_brcm_msgbuf.c: never in the driver's output
FAKE_PASSWORDS = ["correct horse battery", "home-test-pass-1", "office-test-pass-2",
                  "loft-test-pass-3", "attic-test-pass-4", "corp-test-pass-5",
                  "wrong-test-pass-6"]


@pytest.fixture(scope="module")
def run_output(tmp_path_factory):
    if shutil.which("cc") is None:
        pytest.skip("no C compiler")
    exe = tmp_path_factory.mktemp("brcm") / "test_brcm_msgbuf"
    subprocess.run(
        ["cc", "-std=c11", "-Wall", "-Wextra", "-Werror", "-DBRCM_HOST_TEST",
         "-I", str(ROOT / "tests/c"), "-I", str(SRC),
         str(ROOT / "tests/c/test_brcm_msgbuf.c"), str(SRC / "brcm_msgbuf.c"),
         str(SRC / "brcm_fwil.c"), str(SRC / "brcm_conn.c"), "-o", str(exe)],
        check=True)
    out = subprocess.run([str(exe)], capture_output=True, text=True, timeout=120)
    assert out.returncode == 0, out.stdout[-4000:]
    return out.stdout


def test_brcm_msgbuf_against_simulated_dongle(run_output):
    assert "all tests passed" in run_output
    assert "conn tests done" in run_output
    # the driver's own log lines the hardware run is judged by
    assert "wlan: msgbuf up: 64 rx" in run_output
    assert "wlan: interface up: OK" in run_output
    assert "wlan: CONNECTED to a0:b1:c2:d3:e4:f5" in run_output
    assert "wlan: firmware security: WPA3-SAE yes" in run_output
    assert "wlan: signal: RSSI" in run_output


def test_no_password_in_driver_output(run_output):
    for pw in FAKE_PASSWORDS:
        assert pw not in run_output
