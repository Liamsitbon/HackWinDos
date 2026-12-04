"""`j613 usb hotplug` switch: which m1n1 hot-plug mode a run asks for.

firmware/usb-hotplug (written by scripts/j613) or J613_USB_HOTPLUG in the environment:
  absent          -> 0 off (the default; nothing changes)
  "on" / empty    -> 1 cable event -> HCE to Windows -> ordered PHY + DWC3 reset at its
                       controller reset (implies `j613 usb reset`)
  "watch"         -> 2 log cable events only ("usbhp:" lines), Windows untouched
m1n1: P_HV_USB_HOTPLUG_MODE (src/hv_usb_hotplug.c).
"""

from pathlib import Path

OFF, ON, WATCH = 0, 1, 2

_WORDS = {"": ON, "1": ON, "on": ON, "hotplug": ON, "2": WATCH, "watch": WATCH,
          "0": OFF, "off": OFF}


def parse(text):
    """Mode for the contents of the switch; ValueError for anything else."""
    word = (text or "").strip().lower()
    if word not in _WORDS:
        raise ValueError(f"usb hotplug: unknown mode {text!r} (on, watch or off)")
    return _WORDS[word]


def mode_from(env, firmware_dir):
    """The mode a run uses: the environment wins over firmware/usb-hotplug."""
    if env.get("J613_USB_HOTPLUG") is not None:
        return parse(env["J613_USB_HOTPLUG"])
    switch = Path(firmware_dir) / "usb-hotplug"
    if not switch.exists():
        return OFF
    return parse(switch.read_text())


def describe(mode):
    return {OFF: "off", ON: "on", WATCH: "watch"}[mode]
