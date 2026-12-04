# Source history and hardware variants

These source trees are part of HackWinDos `main`. Each directory is the
complete Git tree of the listed revision, including its build inputs,
documentation, and original license. Git histories available in
[SOURCE-REFS.tsv](SOURCE-REFS.tsv) identify all public branch tips discovered
on 2026-12-04 and the original project's published tags. The synchronization
commit joins the public branch histories so they can be explored from this
repository.

| Directory | Source revision | Platform scope |
| --- | --- | --- |
| [paulsmir-j313](paulsmir-j313) | [paulsmir/windows-on-m1 `main`](https://github.com/paulsmir/windows-on-m1/tree/6c656732118a7222249590b5073f6489445714d3) | Original M1 Air. New AGX/WDDM and AppleANS storage source and evidence. |
| [elfaria-j316s](elfaria-j316s) | [ElfariaKensington/windows-on-m1-pro `main`](https://github.com/ElfariaKensington/windows-on-m1-pro/tree/4ddf9ccda56c75c5d78bf0fc92a6d5a540a0efa8) | M1 Pro platform, native input and Wi-Fi work. Its README records that USB and interactive install remained unverified. |
| [arditspark-j313](arditspark-j313) | [arditspark/windows-on-m1 `main`](https://github.com/arditspark/windows-on-m1/tree/922fa2c80b707a64792db483690e5bd0933a87bb) | M1 SPI-HID timing and stall diagnostics. |
| [kiwamijp-j313](kiwamijp-j313) | [KiwamiJP/windows-on-m1 `main`](https://github.com/KiwamiJP/windows-on-m1/tree/1a247525175fce61484e75e0915adc452475a0c2) | Existing common M1 checkpoint. |
| [tttttianqiu-j613](tttttianqiu-j613) | [tttttianqiu-maker/windows-on-m1 `j613-bringup`](https://github.com/tttttianqiu-maker/windows-on-m1/tree/a457f5aa56ff76ff8a5f4ae5537d9930dcf2ce8f) | M3 Air work on MTP input, SMC battery and backlight, standalone logging and USB reset. The fork's `main` is the older M1 tree plus a project README. |

The root J413 target uses its existing m1n1, Mu and ACPI contracts and exact
USB ARM64 fallback selector. J313 graphics/storage addresses, J316s Wi-Fi
resources and J613 register maps are specific to their boards. Imported
[portable AppleANS code](../drivers/storage/appleans) is available for local
testing with synthetic data. Windows boot, the J413 SSD handoff, AGX
acceleration and input on the M2 still require separate native hardware tests.

Nested firmware gitlinks retain the recorded source revisions. They are
optional in the outer checkout, so a normal clone does not initialize the
firmware for all platforms. For a nested firmware dependency, use its explicit
path with `git submodule update --init --checkout -- <path>`. Build and install
instructions in each snapshot apply to its named platform.
