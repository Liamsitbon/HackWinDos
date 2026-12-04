"""Which wall clock run_uefi.py hands to Windows (`j613 clock`).

Mu's VirtualRealTimeClockLib reads ADT /chosen "wom-wall-clock" = (local seconds since
1970, CNTPCT at that moment). Without the property (or with a value before 2020) Mu
falls back to its old relative 2019-01 clock, which Windows itself moves forward to its
own minimum date (the Windows install on the Air showed 01.04.2024 that way).

Why a switch: the Windows install on the Air was made while the guest clock read
2024-04, so its local account password was set then. The real clock (build 47+) makes
that password ~2.5 years old, far past Windows' default 42-day maximum age, and the
passwordless autologon stops at "password has expired" with no keyboard to get past it.
`j613 clock off` boots Windows on the old clock for one run, so autologon works and the
j613-nopwexpire job can make the passwords never expire; then `j613 clock on`.

firmware/clock (missing = on):
  off              no property: Mu's old 2019-01 clock (Windows moves it to its minimum)
  YYYY-MM-DD       that local date at 12:00, counting from the moment of the run
  YYYY-MM-DDTHH:MM that local time
  anything else    the real time (and a warning)
"""
import datetime
import re

MU_MIN = 1577836800   # 2020-01-01: Mu ignores anything earlier (and falls back to 2019)
MU_MAX = 4102444800   # 2100-01-01

_DATE = re.compile(r"^(\d{4})-(\d{2})-(\d{2})(?:[T ](\d{2}):(\d{2}))?$")


def parse_setting(text):
    """'on' | 'off' | (y, m, d, hh, mm); raises ValueError for a bad setting."""
    s = (text or "").strip().lower()
    if s in ("", "on", "real", "host"):
        return "on"
    if s == "off":
        return "off"
    m = _DATE.match(s.upper().replace(" ", "T"))
    if not m:
        raise ValueError(f"clock setting {text.strip()!r}: use on, off or YYYY-MM-DD[THH:MM]")
    y, mo, d = int(m[1]), int(m[2]), int(m[3])
    hh = int(m[4]) if m[4] else 12
    mm = int(m[5]) if m[5] else 0
    try:
        datetime.datetime(y, mo, d, hh, mm)  # validates the date
    except ValueError:
        raise ValueError(f"clock setting {text.strip()!r}: no such date/time") from None
    return (y, mo, d, hh, mm)


def wall_seconds(setting, now, gmtoff):
    """Local seconds since 1970 for the "wom-wall-clock" property, or None for no property.

    setting: parse_setting() result; now: time.time(); gmtoff: local UTC offset in seconds.
    """
    if setting == "off":
        return None
    if setting == "on":
        return int(now) + int(gmtoff)
    y, mo, d, hh, mm = setting
    # "local seconds since 1970" = the local wall time read as if it were UTC
    secs = int(datetime.datetime(y, mo, d, hh, mm, tzinfo=datetime.timezone.utc).timestamp())
    if not MU_MIN <= secs < MU_MAX:
        return None  # Mu would ignore it anyway: same as off
    return secs


def describe(setting):
    if setting == "on":
        return "real time"
    if setting == "off":
        return "off (Mu's old 2019 clock; Windows moves it to its minimum date)"
    return "fixed start %04d-%02d-%02d %02d:%02d" % setting
