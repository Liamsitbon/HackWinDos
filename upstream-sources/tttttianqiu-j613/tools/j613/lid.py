"""`j613 lid` switch: which m1n1 lid switch + power button mode a run asks for.

firmware/lid (written by scripts/j613) or J613_LID in the environment:
  absent          -> 0 off (the default: Windows sees no lid and no power button)
  "on" / empty    -> 1 SMC events: m1n1 keeps the SMC session booted, enables its
                       notifications (key NTAP) and re-reads MSLD/bHLD every second
  "poll"          -> 2 no events: m1n1 boots, reads and quiesces the SMC every 2 s
                       (a power button press shorter than that can be missed)
m1n1: P_HV_LID_MODE (src/hv_lid.c); Windows: DSDT LID0 / PWRB / LGED. docs/J613-LID.md.
"""

from pathlib import Path

OFF, ON, POLL = 0, 1, 2

_WORDS = {"": ON, "1": ON, "on": ON, "events": ON, "2": POLL, "poll": POLL,
          "0": OFF, "off": OFF}


def parse(text):
    """Mode for the contents of the switch; ValueError for anything else."""
    word = (text or "").strip().lower()
    if word not in _WORDS:
        raise ValueError(f"lid: unknown mode {text!r} (on, poll or off)")
    return _WORDS[word]


def mode_from(env, firmware_dir):
    """The mode a run uses: the environment wins over firmware/lid."""
    if env.get("J613_LID") is not None:
        return parse(env["J613_LID"])
    switch = Path(firmware_dir) / "lid"
    if not switch.exists():
        return OFF
    return parse(switch.read_text())


def describe(mode):
    return {OFF: "off", ON: "on (SMC events)", POLL: "poll (SMC read every 2 s)"}[mode]
