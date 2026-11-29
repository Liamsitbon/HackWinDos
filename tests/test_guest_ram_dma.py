"""m1n1's device models (virtio-net hv_vnet.c, NVMe hv_nvme_queue.c) DMA only into guest RAM.

stage 2 maps MMIO as hardware too, so m1n1_windows/src/hv_guest_ram.c accepts an address only
when its stage-2 target lies in DRAM. These tests tie that rule to the guest layouts: every
guest RAM region of config/j313-guest-layout.json and config/j613-guest-layout.json is DRAM
(accepted), and every device window the hypervisor puts into the guest is not (refused).
The C behaviour itself is covered by tests/c/test_vnet.c and
m1n1_windows/tests/hv_nvme_queue_test.c.
"""
import re
from pathlib import Path

import pytest

from guest_layout import load_layout

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "m1n1_windows/src"

# DRAM as the boards' ADT reports it (/chosen dram-base, dram-size): J313 M1 8 GB,
# J613 M3 16 GB (tools/j613_layout.py --dram-base 0x10000000000 --dram-size 16G).
BOARDS = {
    "j313": (0x800000000, 8 << 30),
    "j613": (0x10000000000, 16 << 30),
}


def in_dram(board, start, size):
    base, dram = BOARDS[board]
    return base <= start and start + size <= base + dram


@pytest.mark.parametrize("board", sorted(BOARDS))
def test_guest_ram_of_the_layout_is_dram(board):
    layout = load_layout(ROOT / f"config/{board}-guest-layout.json")
    assert in_dram(board, layout.phys_base, layout.ram_end - layout.phys_base)
    # the low-memory window is an IPA alias; its stage-2 target (the backing) is DRAM
    assert in_dram(board, layout.low_mem_pa, layout.low_mem_size)
    assert in_dram(board, layout.virtual_fb_base, layout.virtual_fb_size)


@pytest.mark.parametrize("board", sorted(BOARDS))
def test_device_windows_are_not_dram(board):
    layout = load_layout(ROOT / f"config/{board}-guest-layout.json")
    for name in ("pci_ecam", "pci_bar_window", "xhci_base"):
        assert not in_dram(board, getattr(layout, name), 0x4000), name
    # the AVHD keyboard/trackpad page (IPA 0x5300000000) is a hook, and not DRAM either
    assert not in_dram(board, 0x5300000000, 0x4000)


def test_device_models_translate_guest_addresses_only_through_hv_guest_ram():
    """hv_ipa_to_pa() alone accepts MMIO; the DMA paths must use hv_guest_ram_ptr()."""
    for name in ("hv_vnet.c", "hv_nvme_queue.c"):
        text = (SRC / name).read_text()
        assert "hv_ipa_to_pa(" not in text, name
        assert "hv_guest_ram_ptr(" in text, name
    guard = (SRC / "hv_guest_ram.c").read_text()
    assert re.search(r"#define DRAM_BASE ram_base", guard)
    assert re.search(r"#define DRAM_SIZE mem_size_actual", guard)
    assert "hv_guest_ram.o" in (ROOT / "m1n1_windows/Makefile").read_text()
