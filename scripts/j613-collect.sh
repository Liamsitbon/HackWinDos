#!/bin/sh
# j613 collect: one file to send to Claude after a run.
# ~/Desktop/j613-report-<date>-<time>.tar.gz holds hv.log, the `j613 input` verdict,
# `j613 status`, `j613 doctor` (offline), the repo/build state and the key files of the
# newest runs/<time>/ folder. Never firmware/ (Apple firmware, the Wi-Fi network file) and
# never the Wi-Fi password: files are copied one by one from a fixed list, the network
# name is left out of the status, and the password (and its WPA2 key) is cut out of every
# collected file before packing; when that cannot be done, nothing is written.
cd "$(dirname "$0")/.." || exit 1
PY=proxyenv/bin/python; [ -x "$PY" ] || PY=python3

STAMP=$(date +%Y%m%d-%H%M%S)
NAME=j613-report-$STAMP
OUTDIR=${J613_COLLECT_DIR:-$HOME/Desktop}
mkdir -p "$OUTDIR" || exit 1
T=$(mktemp -d) || exit 1
trap 'rm -rf "$T"' EXIT
D=$T/$NAME
mkdir -p "$D/run"

# hv.log: whole up to 64 MB, otherwise its start and end (as j613-run.sh keeps them)
if [ -f hv.log ]; then
    if [ "$(wc -c < hv.log | tr -d ' ')" -le 67108864 ]; then cp hv.log "$D/hv.log"
    else head -c 16000000 hv.log > "$D/hv-head.log"; tail -n 100000 hv.log > "$D/hv-tail.log"; fi
    sh scripts/j613-input.sh hv.log > "$D/input.txt" 2>&1
else
    echo "no hv.log" > "$D/input.txt"
fi
for f in guest-uart.log fb-info.json; do [ -f "$f" ] && cp "$f" "$D/"; done

# status without the Wi-Fi network's name (wifi_net.py never prints the password)
sh scripts/j613 status 2>&1 | sed -e 's/^Wi-Fi net  : ".*"$/Wi-Fi net  : (set; name not included)/' \
    -e 's/^Wi-Fi nets : ".*$/Wi-Fi nets : (set; names not included)/' > "$D/status.txt"
J613_DOCTOR_OFFLINE=1 sh scripts/j613-doctor.sh > "$D/doctor.txt" 2>&1

{
    echo "collected: $STAMP"
    git log -1 --format='root: %H %ad %s' 2>/dev/null
    git rev-parse --abbrev-ref HEAD 2>/dev/null
    git status --short 2>/dev/null | grep -v '^?? firmware/'
    git submodule status 2>/dev/null
    echo "--- installed build (dist/j613/debug-uart/MANIFEST.json)"
    cat dist/j613/debug-uart/MANIFEST.json 2>/dev/null || echo none
    echo "--- installed tarball sha256: $(cat runs/.installed-tarball 2>/dev/null)"
    echo "--- rejected tarball sha256: $(cat runs/.rejected-tarball 2>/dev/null)"
} > "$D/repo.txt"

# the newest run folder: runs/.last (the watcher's) or the newest runs/<time>
R=$(cat runs/.last 2>/dev/null)
[ -n "$R" ] && [ -d "$R" ] || R=$(ls -dt runs/2* 2>/dev/null | head -n 1)
if [ -n "$R" ] && [ -d "$R" ]; then
    echo "$R" > "$D/run/FOLDER"
    for f in summary.txt screen.png hv-tail.log hv-head.log console.log display.log guest-uart.log; do
        [ -f "$R/$f" ] && cp "$R/$f" "$D/run/"
    done
fi

# cut the Wi-Fi password and its WPA2 key out of everything collected
if [ -e firmware/wifi-net ]; then
    "$PY" - "$D" <<'EOF' || { echo "could not check the report for the Wi-Fi password: nothing written"; exit 1; }
import os, sys
sys.path.insert(0, "tools/j613")
import wifi_net
nets = wifi_net.load_all("firmware/wifi-net") or []
import json
try:  # unreadable/hand-edited file: also take the raw values, if there are any
    raw = json.load(open("firmware/wifi-net", encoding="utf-8"))
    for e in raw.get("networks", [raw]):
        if e.get("password"):
            nets.append((e.get("ssid", "").encode("utf-8"), e["password"]))
except Exception:
    pass
secrets = []
for ssid, pw in nets:
    if not pw:
        continue
    secrets.append(pw.encode("utf-8"))
    if ssid:
        try:
            pmk = wifi_net.wpa2_pmk(ssid, pw).hex()
            secrets += [pmk.encode(), pmk.upper().encode()]
        except Exception:
            pass
for top, _, files in os.walk(sys.argv[1]):
    for name in files:
        p = os.path.join(top, name)
        data = open(p, "rb").read()
        new = data
        for s in secrets:
            new = new.replace(s, b"[wifi password removed]")
        if new != data:
            open(p, "wb").write(new)
EOF
fi

OUT=$OUTDIR/$NAME.tar.gz
tar -czf "$OUT" -C "$T" "$NAME" || { echo "could not write $OUT"; exit 1; }
echo "report: $OUT ($(du -k "$OUT" | cut -f1) KB)"
echo "send this file to Claude (it has no firmware and no Wi-Fi password)"
[ -z "${J613_NO_OPEN:-}" ] && open -R "$OUT" 2>/dev/null
exit 0
