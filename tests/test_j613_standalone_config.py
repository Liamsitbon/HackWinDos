"""J613 standalone switches: the shipped example parses in m1n1 and keeps standalone off.

m1n1 reads m1n1/j613-standalone.conf from the stub ESP (hv_j613_config.c) instead of the
Hackintosh's firmware/ folder. The example must stay valid for that parser, must not
turn standalone on, and must name every switch the parser knows.
"""
import re
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "m1n1_windows/src"
EXAMPLE = ROOT / "config/j613-standalone.conf.example"

HARNESS = r"""
#include <stdio.h>
#include "hv_j613_config.h"
int main(int argc, char **argv) {
    static char text[HV_J613_CONFIG_MAX_SIZE + 1];
    struct hv_j613_config c;
    if (argc != 2)
        return 1;
    FILE *f = fopen(argv[1], "rb");
    size_t n = fread(text, 1, sizeof(text), f);
    fclose(f);
    if (!hv_j613_config_parse(text, n, &c))
        return 2;
    printf("%d %d %d %d %u %d %d %d %u %d\n", c.standalone, c.mtp, c.trackpad, c.screen,
           c.screen_rows, c.battery, c.kbdlight == HV_J613_KBDLIGHT_OFF ? -1 : (int)c.kbdlight,
           c.usb_reset, c.unknown_keys, c.log_esp);
    return 0;
}
"""


@pytest.fixture(scope="module")
def parser(tmp_path_factory):
    if shutil.which("cc") is None:
        pytest.skip("no C compiler")
    d = tmp_path_factory.mktemp("conf")
    (d / "p.c").write_text(HARNESS)
    exe = d / "p"
    subprocess.run(["cc", "-std=c11", "-Wall", "-Wextra", "-Werror", "-I", str(SRC),
                    str(d / "p.c"), str(SRC / "hv_j613_config.c"), "-o", str(exe)], check=True)
    return exe


def run(parser, path):
    return subprocess.run([str(parser), str(path)], capture_output=True, text=True)


def test_example_is_valid_and_off(parser):
    res = run(parser, EXAMPLE)
    assert res.returncode == 0
    standalone, mtp, trackpad, screen, rows, battery, kbd, usb, unknown, log = \
        map(int, res.stdout.split())
    assert (standalone, mtp, trackpad, screen, rows, battery, kbd, usb, unknown, log) == \
        (0, 1, 1, 1, 0, 0, -1, 0, 0, 1)


def test_example_names_every_switch_the_parser_knows():
    source = (SRC / "hv_j613_config.c").read_text()
    known = set(re.findall(r'equals\(k, kn, "([a-z_]+)"\)', source))
    named = set(re.findall(r"^([a-z_]+)=", EXAMPLE.read_text(), re.M))
    assert known == named


def test_turning_it_on_and_a_typo(parser, tmp_path):
    on = tmp_path / "on.conf"
    on.write_text(EXAMPLE.read_text().replace("standalone=off", "standalone=on"))
    assert run(parser, on).stdout.split()[0] == "1"
    typo = tmp_path / "typo.conf"
    typo.write_text("standalone=on\nkbdlight=bright\n")
    assert run(parser, typo).returncode == 2  # invalid file: never launches


def test_log_switch(parser, tmp_path):
    """log=esp|off (hv_j613_log.c): esp by default, off turns the ESP write off, nothing else."""
    off = tmp_path / "off.conf"
    off.write_text(EXAMPLE.read_text().replace("log=esp", "log=off"))
    assert run(parser, off).stdout.split()[-1] == "0"
    default = tmp_path / "default.conf"
    default.write_text("standalone=on\n")
    assert run(parser, default).stdout.split()[-1] == "1"
    bad = tmp_path / "bad.conf"
    bad.write_text("log=on\n")
    assert run(parser, bad).returncode == 2
