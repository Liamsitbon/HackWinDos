#!/bin/bash
# Leave this running in a Terminal on the macOS debug host:
#
#   ~/src/windows-on-m1/scripts/j613-autorun.sh
#
# It starts scripts/j613-run.sh by itself whenever
#   - a new ~/Downloads/j613-*.tar.gz build appears, or
#   - the file runs/.go appears (a request for another run of the same build).
# When the Air has to be cold-booted it shows a notification and says so out
# loud. Results land in runs/<time>/ (summary.txt, screen.png) and runs/.last
# names the newest run folder. Stop it with Ctrl-C.
#
# Follow mode (default on): when a run ends because the guest rebooted the Air
# (Windows setup reboots several times), the next run starts by itself as soon as
# the Air is back at "Running proxy..." (up to J613_FOLLOW_MAX times in a row).
# J613_FOLLOW=0 turns it off.
set -u
ROOT=$(cd "$(dirname "$0")/.." && pwd)
cd "$ROOT" || exit 1
mkdir -p runs

notify() {
    osascript -e "display notification \"$1\" with title \"J613\"" >/dev/null 2>&1
    say "$1" >/dev/null 2>&1 &
}

# Builds only: the Wi-Fi firmware pack (j613-wifi-fw-*.tar.gz, `j613 wififw`), a `j613
# collect` report (j613-report-<time>.tar.gz) and the Air's scripts/j613-probe.sh output
# (j613-probe-<time>.tar.gz, AirDropped) also land in ~/Downloads and match
# j613-*.tar.gz, but they are not builds. The same filter is in scripts/j613 (status, go),
# j613-run.sh, j613-doctor.sh and j613-go.sh.
newest_build() { ls -t "$HOME"/Downloads/j613-*.tar.gz 2>/dev/null | grep -v -E '/j613-(wifi-fw-|(report|probe)-[0-9]{8}-[0-9]{6})' | head -n 1; }
# A tarball that is still being written (j613 build, curl, a browser) changes size;
# hashing and installing it half-written would install, then reinstall, the build.
settled() { s1=$(wc -c < "$1" 2>/dev/null); sleep "${J613_TEST_SETTLE:-2}"; [ -n "$s1" ] && [ "$s1" = "$(wc -c < "$1" 2>/dev/null)" ]; }
newest_run() { ls -td runs/2*/ 2>/dev/null | head -n 1 | tr -d '\n'; }

# One watcher at a time (runs/.watcher.pid): a second one (`j613 watch` typed in a second
# window) would start j613-run.sh for the same build, and each j613-run.sh stops the other
# one's runner (pkill run_uefi.py) in the middle of the boot.
LOCK=runs/.watcher.pid
take_lock() { ( set -C; echo $$ > "$LOCK" ) 2>/dev/null; }
if ! take_lock; then
    P=$(cat "$LOCK" 2>/dev/null)
    if [ -n "$P" ] && [ "$P" != $$ ] && kill -0 "$P" 2>/dev/null &&
       ps -p "$P" -o command= 2>/dev/null | grep -q j613-autorun; then
        echo "another watcher is already running (pid $P): use its window (Ctrl-C there stops it)"
        exit 1
    fi
    rm -f "$LOCK"   # left behind by a watcher that was killed (or a reboot)
    take_lock || { echo "cannot write $ROOT/$LOCK"; exit 1; }
fi
trap '[ "$(cat "$LOCK" 2>/dev/null)" = "$$" ] && rm -f "$LOCK"' EXIT
trap 'exit 130' INT
trap 'exit 143' TERM HUP

FOLLOW=${J613_FOLLOW:-1}; FOLLOW_MAX=${J613_FOLLOW_MAX:-8}; FOLLOWED=0
echo "J613 autorun: watching ~/Downloads/j613-*.tar.gz and runs/.go (Ctrl-C to stop)"
while true; do
    REASON=""; SUM=""
    B=$(newest_build)
    if [ -n "$B" ] && ! settled "$B"; then
        # Still being written (or just deleted): neither install it nor let a re-run
        # request (runs/.go) start j613-run.sh on it, which would unpack a half file and
        # drop the request. runs/.go stays; look again on the next tick.
        sleep "${J613_TEST_TICK:-5}"
        continue
    fi
    if [ -n "$B" ]; then
        SUM=$(shasum -a 256 "$B" | cut -c1-64)
        if [ "$SUM" = "$(cat runs/.rejected-tarball 2>/dev/null)" ]; then
            :   # did not install (bad archive or SHA256SUMS); reported once below
        elif [ "$SUM" != "$(cat runs/.installed-tarball 2>/dev/null)" ]; then
            REASON="new build $(basename "$B")"
        fi
    fi
    [ -z "$REASON" ] && [ -e runs/.go ] && REASON="run requested"
    if [ -n "$REASON" ]; then
        rm -f runs/.go
        echo; echo "=== $(date '+%H:%M:%S') $REASON"
        if [ "$(ls /dev/cu.usbmodem* 2>/dev/null | grep -c usbmodem)" -lt 2 ]; then
            notify "Cold boot the MacBook Air into Windows 11 now"
        fi
        BEFORE=$(newest_run)
        J613_NO_OPEN=1 scripts/j613-run.sh ${B:+"$B"}
        if [ -n "$SUM" ] && [ "$SUM" != "$(cat runs/.installed-tarball 2>/dev/null)" ] &&
           [ "$(shasum -a 256 "$B" 2>/dev/null | cut -c1-64)" = "$SUM" ]; then
            # Not installed (unpack or checksum failure): do not retry it every 5 s.
            echo "$SUM" > runs/.rejected-tarball
            echo "=== $(basename "$B") did not install; delete it or download it again"
            notify "J613 build did not install, see the watcher window"
        fi
        newest_run > runs/.last
        LASTRUN=$(cat runs/.last)
        if [ "$LASTRUN" = "$BEFORE" ]; then
            # j613-run.sh stopped before starting a run (no Air, no proxy, bad build):
            # runs/.last is the previous run, whose PSCI RESET must not trigger a follow.
            FOLLOWED=0
            notify "J613 run did not start, see the watcher window"
            sleep "${J613_TEST_TICK:-5}"
            continue
        fi
        # The watch window may end while the guest keeps running (idle/time limit):
        # keep waiting for the runner, then look at the live log for a guest reset.
        if [ "$FOLLOW" = 1 ] && pgrep -f run_uefi.py >/dev/null; then
            echo "=== guest still running; waiting for it to reboot or stop (Ctrl-C to quit)"
            while pgrep -f run_uefi.py >/dev/null; do
                sleep 5
                [ -e runs/.go ] && break
                B2=$(newest_build)
                if [ -n "$B2" ]; then
                    S2=$(shasum -a 256 "$B2" | cut -c1-64)
                    [ "$S2" != "$(cat runs/.installed-tarball 2>/dev/null)" ] &&
                        [ "$S2" != "$(cat runs/.rejected-tarball 2>/dev/null)" ] && break
                fi
            done
            tail -n 3000 hv.log > "$LASTRUN/hv-tail.log" 2>/dev/null
        fi
        if [ "$FOLLOW" = 1 ] && ! pgrep -f run_uefi.py >/dev/null &&
           grep -q "PSCI RESET" "$LASTRUN/hv-tail.log" 2>/dev/null &&
           [ "$FOLLOWED" -lt "$FOLLOW_MAX" ]; then
            FOLLOWED=$((FOLLOWED + 1))
            echo "=== guest rebooted the Air: following (#$FOLLOWED), waiting for Running proxy..."
            notify "Windows rebooted the Air. If it does not come back to Running proxy by itself, boot it into Windows 11"
            touch runs/.go
        else
            FOLLOWED=0
            notify "J613 run finished"
        fi
    fi
    sleep "${J613_TEST_TICK:-5}"
done
