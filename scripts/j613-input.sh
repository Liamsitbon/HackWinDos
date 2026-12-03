#!/bin/sh
# j613 input: where the built-in keyboard/trackpad got to in the last run.
# Reads hv.log (or the file given) and prints one verdict per stage, from the
# m1n1 MTP bring-up to Windows draining reports (m1n1 ae2af33+ telemetry,
# "dchid: avhd ..." lines). Read-only.
L=${1:-hv.log}
[ -f "$L" ] || { echo "no $L (run something first)"; exit 1; }

has() { grep -a -q -E "$1" "$L"; }
first() { grep -a -E "$1" "$L" | head -n "${2:-1}"; }
last() { grep -a -E "$1" "$L" | tail -n "${2:-1}"; }
ok() { printf '  [ok]   %s\n' "$*"; }
bad() { printf '  [FAIL] %s\n' "$*"; }
info() { printf '  [..]   %s\n' "$*"; }
FAILED=0
fail() { bad "$*"; FAILED=1; }

echo "== $L ($(wc -l < "$L" | tr -d ' ') lines)"
if has "SError|L2C_ERR_ADR|Unhandled exception"; then
    fail "SError in this run:"
    first "SError|L2C_ERR_ADR|FAR|Unhandled exception" 6 | sed 's/^/         /'
    has "trackpad firmware staged" &&
        echo "         trackpad firmware was on: try 'mv firmware/tpmtfw-j613.bin firmware/tpmtfw-j613.bin.off' + 'j613 again'"
fi

echo "-- m1n1 side"
if has "dchid: MTP bring-up disabled"; then
    fail "MTP bring-up disabled (j613 mtp on)"
elif has "dchid: MTP not running"; then
    fail "MTP coprocessor not running (no keyboard/trackpad possible)"
fi
has "dchid: AVHD device at" && ok "AVHD page mapped" || { has "cannot map the AVHD" && fail "AVHD page not mapped"; }
has "oversized report-size items fixed" || info "no descriptor dump (m1n1 older than ae2af33?)"
if has "bring-up done .*keyboard ready"; then ok "keyboard up in m1n1"; else fail "keyboard not ready in m1n1: $(last 'dchid: bring-up' | sed 's/^.*dchid: //')"; fi
L1=$(last "dchid: keyboard layout code" | sed 's/^.*dchid: //'); [ -n "$L1" ] && info "$L1"
N=$(grep -a -c "dchid: keyboard report #" "$L"); [ "$N" -gt 0 ] && info "$N keyboard reports logged by m1n1 (keys reached the hypervisor)"
if has "trackpad firmware staged"; then
    if has "trackpad [0-9]+ x [0-9]+"; then ok "trackpad up: $(last 'dchid: trackpad [0-9]+ x' | sed 's/^.*dchid: //')"
    else fail "trackpad did not come up:"; first "trackpad (not ready|start failed|not a valid|dimensions unavailable)|cannot DMA-map|power method" 4 | sed 's/^/         /'; fi
else
    info "trackpad firmware off (firmware/tpmtfw-j613.bin absent)"
fi
first "dchid: trackpad report .* (trimmed|unusable|dropped)" 2 | sed 's/^.*dchid: /  [..]   /'

if has "battery: Windows battery ON"; then
    echo "-- battery (experimental, j613 battery on)"
    if has "battery: #[0-9]+ [0-9]+% (AC|battery) "; then
        ok "m1n1 reads the SMC: $(last 'battery: #' | sed 's/^.*battery: //')"
    elif has "battery: #"; then
        fail "SMC answered but no battery: $(last 'battery: #' | sed 's/^.*battery: //')"
    else
        fail "no battery reading from the SMC: $(last 'battery: (SMC unavailable|read kept back)' | sed 's/^.*battery: //')"
    fi
    K=$(grep -a -c "battery: read kept back" "$L")
    [ "$K" -gt 0 ] && info "$K SMC reads kept back (Windows kept the last good values)"
    if has "battery: Windows read the battery flags"; then ok "Windows found the battery (BAT0 _STA)"
    else fail "Windows never looked at the battery (Mu FD older than build 44, or Windows did not boot)"; fi
    if has "battery: Windows read _BST"; then ok "Windows reads the charge level (_BST)"
    else info "Windows never read the charge level (_BST) yet"; fi
    if has "battery: Windows connected the battery event interrupt"; then ok "instant updates: Windows connected the battery event interrupt (GED)"
    else info "no battery event interrupt from Windows (GED not started; Windows polls instead)"; fi
    R=$(last "battery: Windows reads after" | sed 's/^.*battery: //'); [ -n "$R" ] && info "$R"
else
    B1=$(last "battery: Windows battery" | sed 's/^.*battery: //'); [ -n "$B1" ] && info "battery: $B1"
fi

K1=$(last "kbdlight: " | sed 's/^.*kbdlight: //'); [ -n "$K1" ] && info "keyboard backlight: $K1"
if has "lid: lid switch \+ power button ON"; then
    echo "-- lid switch + power button (experimental, j613 lid)"
    info "$(last 'lid: lid switch \+ power button ON' | sed 's/^.*lid: lid switch + power button //')"
    if has "lid: start: MSLD ok"; then ok "m1n1 reads the lid (MSLD): $(last 'lid: start:' | sed 's/^.*lid: start: //')"
    else fail "lid state unreadable: $(last 'lid: start:' | sed 's/^.*lid: start: //')"; fi
    has "lid: NTAP write failed" && fail "SMC events not enabled: $(last 'lid: NTAP write failed' | sed 's/^.*lid: //')"
    has "lid: (SMC mailbox error|[0-9]+ SMC reads failed|one SMC poll took)" &&
        fail "m1n1 stopped watching: $(last 'lid: (SMC mailbox error|[0-9]+ SMC reads failed|one SMC poll took)' | sed 's/^.*lid: //')"
    if has "lid: Windows read the lid/button flags"; then ok "Windows found the devices: $(first 'lid: Windows read the lid/button flags' | sed 's/^.*first time //')"
    else fail "Windows never looked at the lid/button (Mu FD without LID0/PWRB, or Windows did not boot)"; fi
    if has "lid: Windows connected the lid/button event interrupt"; then ok "Windows connected the event interrupt (GED LGED)"
    else fail "Windows never connected the lid/button event interrupt (GED LGED not started)"; fi
    N=$(grep -a -c -E "lid: (lid closed|lid opened|power button pressed)" "$L")
    if [ "$N" -gt 0 ]; then
        info "$N lid/button change(s):"
        grep -a -E "lid: (lid closed|lid opened|power button pressed|power button held long)" "$L" | sed 's/^.*lid: /           /' | head -8
        E=$(grep -a -c -E "lid: (lid closed|lid opened|power button pressed) \(SMC event" "$L")
        [ "$E" -gt 0 ] && ok "SMC events arrive ($E)" || info "no SMC event seen: changes came from the 1-2 s reads only"
        T=$(grep -a -c "lid: Windows took events" "$L")
        if [ "$T" -gt 0 ]; then ok "Windows took $T event batch(es) (_EVT -> Notify)"
        else fail "Windows never read the events (no _EVT run)"; fi
    else
        info "no lid/button change seen: close the lid for 3 s and press the power (Touch ID) button once while Windows runs"
    fi
    O=$(grep -a -c "lid: other SMC event" "$L"); [ "$O" -gt 0 ] && info "$O other SMC event(s) ignored (first: $(first 'lid: other SMC event' | sed 's/^.*event //; s/ .*//'))"
fi
if has "usbhp: mode (ON|WATCH)"; then
    echo "-- USB hot-plug (experimental, j613 usb hotplug)"
    info "$(last 'usbhp: mode' | sed 's/^.*usbhp: //')"
    if has "usbhp: hpm1 initial"; then ok "port controller (hpm1) readable: $(first 'usbhp: hpm1 initial' | sed 's/^.*usbhp: hpm1 initial //')"
    elif has "usbhp: hpm1 STATUS read failed"; then fail "port controller (hpm1) not readable: $(last 'usbhp: hpm1 STATUS read failed' | sed 's/^.*usbhp: //')"
    else info "the watch never sampled the port controller (Windows did not get this far?)"; fi
    N=$(grep -a -c "usbhp: event #" "$L")
    if [ "$N" -gt 0 ]; then
        info "$N cable event(s):"
        grep -a "usbhp: event #[0-9]* [a-z]* status" "$L" | sed 's/^.*usbhp: event /           /; s/ int_event=.*plug=/ plug=/' | head -8
    else
        info "no plug/unplug seen: plug a USB stick into the Windows USB-C port (not the proxy cable's) while Windows runs"
    fi
    if has "usbhp: signal #"; then
        S=$(grep -a -c "usbhp: signal #" "$L"); R=$(grep -a -c "usbhp: Windows reset the controller" "$L")
        if [ "$R" -gt 0 ]; then ok "Windows reset the controller $R of $S time(s) it was asked: $(last 'usbhp: Windows reset the controller' | sed 's/^.*controller //; s/ (USBSTS.*//')"
        else fail "Windows never reset the controller after HCE ($S signal(s))"; fi
        has "usbhp: Windows read USBSTS" && info "Windows read USBSTS while asked: $(first 'usbhp: Windows read USBSTS' | sed 's/^.*usbhp: Windows read //')" ||
            info "Windows never read USBSTS while asked (its ISR does not look at it)"
        has "usbhp: xHCI interrupt NOT sent" && info "$(last 'usbhp: xHCI interrupt NOT sent' | sed 's/^.*usbhp: //')"
    fi
    has "usb: ordered reset (skipped|: DWC3 ID)" && fail "ordered reset did not run: $(last 'usb: ordered reset (skipped|: DWC3 ID)' | sed 's/^.*usb: //')"
    grep -a "usbhp: RESULT" "$L" | tail -n 6 | while IFS= read -r line; do
        r=$(echo "$line" | sed 's/^.*usbhp: RESULT //')
        case "$r" in *FAIL*) printf '  [FAIL] %s\n' "$r" ;; *) printf '  [ok]   %s\n' "$r" ;; esac
    done
    has "usbhp: RESULT FAIL" && FAILED=1
fi
if has "wlan: (stage 2 probe|probe \\()"; then
    echo "-- built-in Wi-Fi"
    if has "wlan: link (up after|already up)"; then ok "PCIe link to the Wi-Fi chip is up"
    else fail "no PCIe link to the Wi-Fi chip (lines below say where it stopped)"; fi
    has "wlan: probe OK" && ok "Broadcom chip attached (cores, RAM, OTP)"
    if has "wlan: firmware started after"; then ok "Wi-Fi firmware is running"
    elif has "wlan: (firmware did not start|firmware does not fit|firmware set incomplete|bad shared RAM)"; then fail "Wi-Fi firmware did not start"; fi
    if has "wlan: msgbuf up"; then ok "message rings set up (DMA through the pcie0 DART)"
    elif has "wlan: (ring setup FAILED|ring info looks wrong|DMA pool|DART map failed|pcie0 DART init failed)"; then fail "message ring setup failed"; fi
    has "wlan: DART fault" && fail "the chip hit a DART fault (DMA outside the mapped pool)"
    if has "wlan: MAC [0-9a-f]"; then ok "control channel works (first ioctl answered)"
    elif has "wlan: no answer to the first ioctl"; then fail "no answer to the first ioctl: the control rings do not work"; fi
    if has "wlan: interface up: OK"; then ok "Wi-Fi interface up (CLM, calibration, events)"
    elif has "wlan: (interface up: failed|dongle init FAILED)"; then fail "dongle init failed"; fi
    has "wlan: firmware security: " && info "$(last "wlan: firmware security: " | sed 's/^.*wlan: //')"
    if has "wlan: (joining |[0-9]+ saved network)"; then
        has "wlan: [0-9]+ saved network" && info "$(last "wlan: [0-9]+ saved network" | sed 's/^.*wlan: //')"
        has "wlan: scan: [0-9]+ access points" && info "last $(last "wlan: scan: [0-9]+ access points" | sed 's/^.*wlan: //')"
        grep -a -E "wlan: scan: .* skipped: " "$L" | sed 's/^.*wlan: scan: //' | sort -u | head -n 4 |
            while IFS= read -r X; do info "not joinable: $X"; done
        # the last word on the connection (newer m1n1 reconnects by itself)
        E=$(last "wlan: (CONNECTED to|link lost|no saved network joined|link back without)" | sed 's/^.*wlan: //')
        if has "wlan: CONNECTED to"; then
            case "$E" in
                "link lost"*) fail "connected earlier, link down at the end of the log: $E" ;;
                "no saved network joined"*) fail "connected earlier, no reconnect yet: $E" ;;
                *) ok "$(last "wlan: CONNECTED to" | sed 's/^.*wlan: //')" ;;
            esac
        elif has "SAE authentication failed"; then fail "WPA3 (SAE) authentication failed: password wrong?"
        elif has "handshake timeout"; then fail "joined but the WPA2 handshake failed: password wrong?"
        elif has "was not found|not seen \\(out of range"; then fail "network not found (name, range, hidden, 6 GHz only?)"
        else fail "join failed: $(last "wlan: (join failed|join \".*\" .*failed|no saved network joined)" | sed 's/^.*wlan: //')"; fi
        case "$E" in
            "CONNECTED"*|"link back"*) ;;
            *) J=$(last "wlan: join \".*\" .*failed" | sed 's/^.*wlan: //')
               [ -n "$J" ] && info "last attempt: $J"
               has "wlan: no saved network joined" && info "m1n1 keeps scanning (5, 10, 20, 40, then every 60 s)" ;;
        esac
        has "falling back to WPA2-PSK" && info "$(last "falling back to WPA2-PSK" | sed 's/^.*wlan: //')"
        R=$(last "wlan: reconnected \\(" | sed 's/^.*reconnected (\([0-9]*\).*/\1/')
        [ -n "$R" ] && info "reconnected $R time(s) after link loss"
        [ -z "$R" ] && has "wlan: link DOWN" && info "link went down later: $(last "wlan: link DOWN" | sed 's/^.*wlan: //')"
        G=$(last "wlan: signal: " | sed 's/^.*wlan: //')
        if [ -n "$G" ]; then
            case "$G" in
                *"(weak)"*) info "weak $G (move closer, or a 5 GHz network)" ;;
                *) info "last $G" ;;
            esac
        fi
        S=$(last "wlan: status: " | sed 's/^.*wlan: //'); [ -n "$S" ] && info "last $S"
    fi
    if has "vnet: virtio-net 00:01.0"; then
        echo "-- Wi-Fi adapter in Windows (virtio-net 00:01.0, NetKVM)"
        has "vnet: BAR0 at" && ok "Windows/UEFI enumerated the adapter" || info "adapter not enumerated yet (Windows did not get to PCI, or no BAR)"
        if has "vnet: guest driver up"; then ok "NetKVM driver running in Windows"
        else fail "no Windows driver on the adapter: scripts/j613-netkvm.sh in macOS on the Air, then boot Windows once"; fi
        has "vnet: device error" && fail "$(last "vnet: device error" | sed 's/^.*vnet: //')"
        V=$(last "vnet: guest (driver up|no driver), " | sed 's/^.*vnet: //')
        if [ -n "$V" ]; then
            info "$V"
            echo "$V" | grep -q -E "tx [1-9]" && ok "Windows sends through the Wi-Fi"
            echo "$V" | grep -q -E "rx [1-9]" && ok "Windows receives from the Wi-Fi"
        fi
    fi
    grep -a "wlan: " "$L" | grep -a -v -E "wlan: (fw: |status: )" | sed 's/^.*wlan: /  [..]   /' | head -60
    N=$(grep -a -c "wlan: fw: " "$L")
    if [ "$N" -gt 0 ]; then
        info "firmware console ($N lines, first 15):"
        grep -a "wlan: fw: " "$L" | sed 's/^.*wlan: fw: /           /' | head -15
    fi
fi

echo "-- Windows driver (AppleMtpInput)"
if ! has "avhd guest read MAGIC"; then
    fail "the Windows driver never touched the device (not installed, not loading, or Windows did not get this far)"
    echo "         -> Windows-side problem: one macOS boot with scripts/j613-windows-diag.sh (see docs/J613-TONIGHT.md)"
else
    ok "driver started (PrepareHardware read MAGIC)"
    has "avhd guest read STATUS" && ok "driver polls STATUS" || fail "no STATUS read: D0 entry / transport start failed"
    has "read keyboard DESC_LEN" && ok "keyboard descriptor loaded by the driver" || fail "driver never loaded the keyboard descriptor (STATUS keyboard bit not set?)"
    has "avhd guest enabled GSIV" && ok "interrupt GSIV 65 enabled" || info "GSIV 65 never enabled (driver falls back to 100/500 ms polling)"
    has "avhd guest IRQ ack" && ok "transport running (IRQ ack)" || info "no IRQ ack yet"
    if has "popped its first report"; then ok "driver drains reports (input reaches Windows)"
    else info "no report drained yet (no key pressed while Windows ran, or the driver stalls)"; fi
    if has "trackpad firmware staged"; then
        has "read DIMS" && ok "driver loading the trackpad (read DIMS)" || info "driver did not read trackpad DIMS yet"
    fi
    S=$(last "dchid: avhd stats" | sed 's/^.*dchid: avhd stats //'); [ -n "$S" ] && info "last stats: $S"
fi

echo "--"
if [ "$FAILED" = 0 ]; then
    echo "m1n1 + driver path OK. If keys or the cursor still do nothing in Windows, it is the"
    echo "Windows HID side: tell Claude, and paste this output."
else
    echo "First [FAIL] above is where it broke. Paste this output to Claude."
fi
