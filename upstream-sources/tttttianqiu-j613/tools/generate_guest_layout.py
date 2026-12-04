#!/usr/bin/env python3
"""Generate the m1n1 and Mu J313/J613 guest-layout contracts."""

import argparse
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from guest_layout import (
    J613_LAYOUT_VERSION,
    load_layout,
    render_c,
    render_c_j613,
    render_dsc,
    validate_dsc_pcds,
    validate_fdf,
)


CONFIG = ROOT / "config/j313-guest-layout.json"
OUTPUTS = {
    ROOT / "m1n1_windows/src/hv_autonomous_layout.generated.h": render_c,
    ROOT / "mu/Platform/MacBookAirMid2020Pkg/J313GuestLayout.dsc.inc": render_dsc,
}
FDF = ROOT / "mu/Platform/MacBookAirMid2020Pkg/MacBookAirMid2020.fdf"

# J613: m1n1 header generated here; the Mu include and FDF base are written by
# tools/j613_layout.py and only checked here.
J613_CONFIG = ROOT / "config/j613-guest-layout.json"
J613_OUTPUTS = {
    ROOT / "m1n1_windows/src/hv_autonomous_layout_j613.generated.h": render_c_j613,
}
J613_FDF = ROOT / "mu/Platform/MacBookAirM3J613Pkg/MacBookAirM3J613.fdf"
J613_DSC = ROOT / "mu/Platform/MacBookAirM3J613Pkg/J613GuestLayout.dsc.inc"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    layout = load_layout(CONFIG)
    validate_fdf(layout, FDF.read_text())
    j613 = load_layout(J613_CONFIG)
    if j613.layout_version != J613_LAYOUT_VERSION:
        raise ValueError(f"{J613_CONFIG} must carry layout_version {J613_LAYOUT_VERSION:#x}")
    validate_fdf(j613, J613_FDF.read_text())
    validate_dsc_pcds(j613, J613_DSC.read_text())
    stale = []
    jobs = [(path, renderer, layout) for path, renderer in OUTPUTS.items()]
    jobs += [(path, renderer, j613) for path, renderer in J613_OUTPUTS.items()]
    for path, renderer, selected in jobs:
        content = renderer(selected)
        if args.check:
            if not path.exists() or path.read_text() != content:
                stale.append(path.relative_to(ROOT))
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content)
    if stale:
        print("stale generated guest-layout files:", file=sys.stderr)
        for path in stale:
            print(f"  {path}", file=sys.stderr)
        return 1
    if args.check:
        print("guest layout generated files are current")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
