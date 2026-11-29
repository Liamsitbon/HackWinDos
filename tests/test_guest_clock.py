"""Guest wall clock: run_uefi.py hands the host's local time to Mu's RTC through the ADT.

Contract: ADT /chosen "wom-wall-clock" = struct.pack("<QQ", local seconds since 1970,
the Air's CNTPCT at that moment); Mu's AppleSiliconPkg VirtualRealTimeClockLib reads it
once at init and adds the counter delta in GetTime.
"""
import re
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RUN = ROOT / "run_uefi.py"
RTC = ROOT / "mu" / "Silicon" / "Apple" / "AppleSiliconPkg" / "Library" / "VirtualRealTimeClockLib"


def test_host_sets_the_property_before_the_adt_upload():
    text = RUN.read_text()
    set_at = text.index('hv.adt["chosen"].wom_wall_clock = _struct.pack("<QQ", _wall, _cnt)')
    assert set_at < text.index("\nhv.start()")  # hv.start() uploads the ADT
    assert "tm_gmtoff" in text  # local time: Windows keeps the RTC in local time
    assert "align(u.ba.devtree_size)" in text[set_at:text.index("\nhv.start()")]


def test_mu_reads_the_same_property():
    c = (RTC / "VirtualRealTimeClockLib.c").read_text()
    assert '"wom-wall-clock"' in c and "Size >= 16" in c
    assert c.count("ReadUnaligned64") == 2
    assert "EpochToEfiTime" in c and "EFI_UNSPECIFIED_TIMEZONE" in c
    # runtime path: no ADT/MMIO access in LibGetTime
    get_time = c[c.index("LibGetTime("):c.index("LibSetTime(")]
    assert "dt_" not in get_time and "MmioRead" not in get_time
    inf = (RTC / "VirtualRealTimeClockLib.inf").read_text()
    for lib in ("AppleDTLib", "TimeBaseLib", "BaseLib"):
        assert re.search(rf"^\s+{lib}\s*$", inf, re.M), lib
    assert "AppleSiliconPkg/AppleSiliconPkg.dec" in inf


def test_adt_attribute_name_and_layout():
    sys.path.insert(0, str(ROOT / "m1n1_windows" / "proxyclient"))
    from m1n1.adt import ADTNode, ADTNodeStruct

    def prop(name, val):
        return name.encode().ljust(32, b"\0") + struct.pack("<I", len(val)) + val + b"\0" * (-len(val) % 4)

    def node(props, children):
        return struct.pack("<II", len(props), len(children)) + b"".join(props) + b"".join(children)

    root = node([prop("name", b"device-tree\0")], [node([prop("name", b"chosen\0")], [])])
    adt = ADTNode(ADTNodeStruct.parse(root))
    adt["chosen"].wom_wall_clock = struct.pack("<QQ", 1794000000, 0x123456789A)
    blob = adt.build()
    i = blob.index(b"wom-wall-clock\0")
    assert struct.unpack("<I", blob[i + 32:i + 36]) == (16,)
    assert struct.unpack("<QQ", blob[i + 36:i + 52]) == (1794000000, 0x123456789A)
    del adt["chosen"].wom_wall_clock
    assert adt.build() == root


def test_mtp_off_hides_the_avhd_device():
    text = RUN.read_text()
    no_mtp = text[text.index("if no_mtp:"):text.index("elif mtp_fw and")]
    assert 'hv.adt["chosen"].wom_avhd_off' in no_mtp
    assert text.index("if no_mtp:") < text.index("\nhv.start()")
    acpi = (ROOT / "mu" / "Silicon" / "Apple" / "AppleSiliconPkg" / "Drivers" / "AcpiPlatformDxe")
    c = (acpi / "AcpiPlatform.c").read_text()
    assert '"wom-avhd-off"' in c
    # every table goes through the switch before its checksum
    assert c.count("AcpiPlatformApplyHostSwitches ((UINT8 *)CurrentTable, TableSize);\n"
                   "      AcpiPlatformChecksum ((UINT8 *)CurrentTable, TableSize);") == 4
    assert "AppleDTLib" in (acpi / "AcpiPlatformDxe.inf").read_text()


def test_avhd_sta_pattern_is_unique_in_the_dsdt_source():
    """The patch looks for Name(_STA, 0x0F) right after _HID "APPL0613"."""
    asl = (ROOT / "mu" / "Platform" / "MacBookAirM3J613Pkg" / "AcpiTables" / "DSDT.asl").read_text()
    dev = asl[asl.index("Device(AVHD)"):]
    dev = dev[:dev.index("Name(_CRS")]
    assert 'Name(_HID, "APPL0613")' in dev and "Name(_STA, 0x0F)" in dev
    assert asl.count("Name(_STA, 0x0F)") == 1


def test_clock_switch_settings():
    """`j613 clock`: off = no property (Mu's 2019 fallback), a date = that local time."""
    sys.path.insert(0, str(ROOT))
    from tools.j613 import guest_clock as g
    import calendar
    import pytest

    assert g.parse_setting("") == "on" and g.parse_setting("on\n") == "on"
    assert g.parse_setting(" OFF ") == "off"
    assert g.parse_setting("2024-04-02") == (2024, 4, 2, 12, 0)
    assert g.parse_setting("2024-04-02T08:30") == (2024, 4, 2, 8, 30)
    for bad in ("yesterday", "2024-13-01", "2024-02-30", "2024-4-2"):
        with pytest.raises(ValueError):
            g.parse_setting(bad)

    now, gmtoff = 1795000000.7, 3600
    assert g.wall_seconds("on", now, gmtoff) == 1795000000 + 3600
    assert g.wall_seconds("off", now, gmtoff) is None
    assert g.wall_seconds((2024, 4, 2, 12, 0), now, gmtoff) == calendar.timegm((2024, 4, 2, 12, 0, 0))
    # Mu ignores anything before 2020 / from 2100: treat it as off, never a bogus value
    assert g.wall_seconds((2019, 6, 1, 12, 0), now, gmtoff) is None
    assert g.wall_seconds((2100, 1, 1, 0, 0), now, gmtoff) is None
    assert g.MU_MIN == 1577836800 and g.MU_MAX == 4102444800
    c = (RTC / "VirtualRealTimeClockLib.c").read_text()
    assert "Seconds >= 1577836800ULL && Seconds < 4102444800ULL" in c


def test_run_uefi_reads_the_clock_switch():
    text = RUN.read_text()
    block = text[text.index("guest_clock as _gclock"):text.index("\nhv.start()")]
    assert '"firmware" / "clock"' in block and "J613_CLOCK" in block
    assert "if _wall is None:" in block  # off: no property at all
