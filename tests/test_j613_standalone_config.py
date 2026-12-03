"""J613 standalone switches: the shipped example parses in m1n1 and keeps standalone off.

m1n1 reads m1n1/j613-standalone.conf from the stub ESP (hv_j613_config.c) instead of the
Hackintosh's firmware/ folder. The example must stay valid for that parser, must not
turn standalone on, and must name every switch the parser knows.

The wall clock settings (clock=, tz=, utc_offset_minutes=; hv_j613_rtc.c) are checked
against the assisted path's tools/j613/guest_clock.py and against the system tz
database (zoneinfo), whose TZif footers are the POSIX TZ strings tz= takes.
"""
import calendar
import datetime
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "m1n1_windows/src"
EXAMPLE = ROOT / "config/j613-standalone.conf.example"

HARNESS = r"""
#include <stdio.h>
#include <string.h>
#include "hv_j613_config.h"
int main(int argc, char **argv) {
    static char text[HV_J613_CONFIG_MAX_SIZE + 1];
    struct hv_j613_config c;
    if (argc == 3 && !strcmp(argv[1], "clock")) {
        struct hv_j613_clock_setting s;
        if (!hv_j613_clock_parse(argv[2], strlen(argv[2]), &s))
            puts("invalid");
        else if (s.mode == HV_J613_CLOCK_FIXED)
            printf("fixed %lld\n", (long long)s.fixed_local);
        else
            puts(s.mode == HV_J613_CLOCK_ON ? "on" : "off");
        return 0;
    }
    if (argc == 3 && !strcmp(argv[1], "tz")) {
        struct hv_j613_tz tz;
        long long t;
        if (!hv_j613_tz_parse(argv[2], strlen(argv[2]), &tz)) {
            puts("invalid");
            return 0;
        }
        while (scanf("%lld", &t) == 1)
            printf("%d\n", hv_j613_tz_offset_at(&tz, t));
        return 0;
    }
    if (argc != 2)
        return 1;
    FILE *f = fopen(argv[1], "rb");
    size_t n = fread(text, 1, sizeof(text), f);
    fclose(f);
    if (!hv_j613_config_parse(text, n, &c))
        return 2;
    printf("%d %d %d %d %u %d %d %d %u %d %d %d %d %d\n", c.standalone, c.mtp, c.trackpad, c.screen,
           c.screen_rows, c.battery, c.kbdlight == HV_J613_KBDLIGHT_OFF ? -1 : (int)c.kbdlight,
           c.usb_reset, c.unknown_keys, (int)c.clock.mode, c.tz.set, c.tz.std_offset,
           c.tz.has_dst ? c.tz.dst_offset : 0, c.log_esp);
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
                    str(d / "p.c"), str(SRC / "hv_j613_config.c"), str(SRC / "hv_j613_rtc.c"),
                    str(SRC / "hv_adt_edit.c"), "-o", str(exe)], check=True)
    return exe


def run(parser, path):
    return subprocess.run([str(parser), str(path)], capture_output=True, text=True)


def test_example_is_valid_and_off(parser):
    res = run(parser, EXAMPLE)
    assert res.returncode == 0
    fields = tuple(map(int, res.stdout.split()))
    # standalone mtp trackpad screen rows battery kbdlight usb unknown | clock tz std dst | log
    assert fields[:9] == (0, 1, 1, 1, 0, 0, -1, 0, 0)
    # clock=on (the RTC) in the Windows install's zone, W. Europe Standard Time
    # (tools/j613/autoinstall/oobe-unattend.xml): CET/CEST
    assert fields[9:13] == (0, 1, 3600, 7200)
    assert fields[13] == 1  # log=esp


def test_example_names_every_switch_the_parser_knows():
    source = (SRC / "hv_j613_config.c").read_text()
    known = set(re.findall(r'equals\(k, kn, "([a-z_]+)"\)', source))
    text = EXAMPLE.read_text()
    named = set(re.findall(r"^([a-z_]+)=", text, re.M))
    # alternatives that cannot be active together are shown commented out
    alternatives = set(re.findall(r"^#([a-z_]+)=", text, re.M))
    assert known == named | alternatives
    assert not named & alternatives


def test_turning_it_on_and_a_typo(parser, tmp_path):
    on = tmp_path / "on.conf"
    on.write_text(EXAMPLE.read_text().replace("standalone=off", "standalone=on"))
    assert run(parser, on).stdout.split()[0] == "1"
    typo = tmp_path / "typo.conf"
    typo.write_text("standalone=on\nkbdlight=bright\n")
    assert run(parser, typo).returncode == 2  # invalid file: never launches


def test_example_alternative_zone_line_is_valid(parser, tmp_path):
    """Swapping tz= for the commented utc_offset_minutes= line keeps the file valid."""
    text = EXAMPLE.read_text()
    alt = re.search(r"^#(utc_offset_minutes=.*)$", text, re.M)
    assert alt
    conf = tmp_path / "alt.conf"
    conf.write_text(re.sub(r"^tz=.*$", alt[1], text, flags=re.M))
    res = run(parser, conf)
    assert res.returncode == 0
    assert res.stdout.split()[10:13] == ["1", "3600", "0"]
    both = tmp_path / "both.conf"
    both.write_text(text + alt[1] + "\n")
    assert run(parser, both).returncode == 2  # two zone sources: invalid


def _clock(parser, value):
    return subprocess.run([str(parser), "clock", value], capture_output=True, text=True,
                          check=True).stdout.strip()


@pytest.mark.parametrize("value", [
    "on", "ON", "real", "host", "off", "OFF", "2024-04-02", "2024-04-02T08:30",
    "2024-04-02 08:30", "2024-02-29", "2019-06-01", "2100-01-01T00:00",
    "yesterday", "2024-13-01", "2024-02-30", "2024-4-2", "2023-02-29", "2024-04-02T24:00",
])
def test_clock_setting_matches_guest_clock_py(parser, value):
    """clock= takes what firmware/clock takes (except the empty file = on)."""
    sys.path.insert(0, str(ROOT))
    try:
        from tools.j613 import guest_clock as g
    finally:
        sys.path.remove(str(ROOT))
    got = _clock(parser, value)
    try:
        want = g.parse_setting(value)
    except ValueError:
        assert got == "invalid"
        return
    if want in ("on", "off"):
        assert got == want
        return
    assert got == "fixed %d" % calendar.timegm(want + (0,))
    # out of Mu's window: guest_clock leaves the property out; the C side does the same
    # in hv_j613_clock_compute (HV_J613_CLOCK_OUT_OF_RANGE, host test hv_j613_rtc_test)
    secs = int(got.split()[1])
    assert (g.wall_seconds(want, 0, 0) is None) == (not g.MU_MIN <= secs < g.MU_MAX)


ZONES = ["Europe/Berlin", "America/New_York", "Australia/Sydney", "Australia/Lord_Howe",
         "America/Nuuk", "Asia/Jerusalem", "America/Santiago", "Pacific/Chatham",
         "Asia/Kolkata", "America/St_Johns", "Europe/Dublin", "Pacific/Auckland",
         "America/Havana", "Asia/Tehran", "Europe/Chisinau", "UTC"]


def _footer(zone):
    for base in __import__("zoneinfo").TZPATH:
        path = os.path.join(base, zone)
        if os.path.exists(path):
            data = open(path, "rb").read()
            if data[:4] == b"TZif" and data.endswith(b"\n"):
                return data.rstrip(b"\n").rsplit(b"\n", 1)[-1].decode()
    return None


@pytest.mark.parametrize("zone", ZONES)
def test_tz_offsets_match_the_tz_database(parser, zone):
    """tz=<the zone's POSIX footer> gives zoneinfo's UTC offset, hour by hour, 2026-2033."""
    zoneinfo = pytest.importorskip("zoneinfo")
    footer = _footer(zone)
    if not footer:
        pytest.skip(f"no TZif file with a footer for {zone}")
    tz = zoneinfo.ZoneInfo(zone)
    start = calendar.timegm((2026, 1, 1, 0, 0, 0))
    stamps = list(range(start, calendar.timegm((2034, 1, 1, 0, 0, 0)), 3600 - 7))
    res = subprocess.run([str(parser), "tz", footer], input="\n".join(map(str, stamps)),
                         capture_output=True, text=True, check=True)
    got = res.stdout.split()
    assert got and got[0] != "invalid", footer
    want = [int(datetime.datetime.fromtimestamp(t, tz).utcoffset().total_seconds())
            for t in stamps]
    bad = [(datetime.datetime.fromtimestamp(t, datetime.timezone.utc).isoformat(), g, w)
           for t, g, w in zip(stamps, map(int, got), want) if g != w]
    assert not bad, (footer, bad[:5])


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
