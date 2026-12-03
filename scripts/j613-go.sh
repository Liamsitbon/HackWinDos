#!/bin/sh
# j613 go [<build number or name> | <tarball>]: the pre-run checklist in one command.
#   1. repo: when origin has new commits, asks (y/N) and pulls fast-forward only;
#      never resets, merges or rebases (a diverged checkout is left as it is)
#   2. build: the watcher always runs the NEWEST ~/Downloads/j613-*.tar.gz. Checks that
#      it is the one asked for (55 -> j613-55.tar.gz or j613-<name>-55.tar.gz; a path ->
#      that file) and that its SHA256SUMS match; otherwise it says exactly which file to
#      move away, or offers (y/N) to make the asked one the newest (touch: nothing is
#      deleted) or to copy a tarball from elsewhere into ~/Downloads
#   3. prints `j613 status`
#   4. watcher: it belongs in its own Terminal window (it shows the run, asks for cold
#      boots, Ctrl-C stops it), so when it is not running j613 go only offers (y/N) to
#      open one with it (macOS Terminal); nothing runs hidden in the background
#   5. the run: a build the watcher has not installed yet starts by itself (a re-run
#      request on top would run it twice); an installed one gets `j613 again`
# Answers come from the terminal; with no terminal every question is a "no".
# Exit status: 0 when the run is queued or starts by itself, 1 when something is left
# for you (the message says what), 2 for bad usage.
cd "$(dirname "$0")/.." || exit 1
ROOT=$(pwd)
DL=$HOME/Downloads

say()  { printf '==> %s\n' "$*"; }
info() { printf '    %s\n' "$*"; }
stop() { printf 'STOP: %s\n' "$1"; shift; for l in "$@"; do printf '      %s\n' "$l"; done; exit 1; }
# ask "<question>": 0 on y/yes; anything else, EOF or no terminal is a no
ask() {
    printf '%s [y/N] ' "$1"
    if [ -n "${J613_GO_ANSWERS+x}" ]; then   # tests: one answer per question, in order
        A=${J613_GO_ANSWERS%%,*}
        case "$J613_GO_ANSWERS" in *,*) J613_GO_ANSWERS=${J613_GO_ANSWERS#*,} ;; *) J613_GO_ANSWERS= ;; esac
        echo "$A"
    elif [ -t 0 ]; then read -r A || A=
    else
        # stdin is not the terminal (a pipe): ask the terminal itself, in a subshell, so a
        # missing one (cron, ssh without -t) is a plain "no" instead of ending the script
        A=$( (IFS= read -r a </dev/tty && printf '%s' "$a") 2>/dev/null ) || A=
        [ -n "$A" ] || echo "(no answer: no)"
    fi
    case "$A" in y|Y|yes|YES|Yes) return 0 ;; *) return 1 ;; esac
}
# every build in ~/Downloads, newest first (the watcher's filter, j613-autorun.sh)
builds() { ls -t "$DL"/j613-*.tar.gz 2>/dev/null | grep -v -E '/j613-(wifi-fw-|(report|probe)-[0-9]{8}-[0-9]{6})'; }
watcher_pid() {
    P=$(cat runs/.watcher.pid 2>/dev/null)
    if [ -n "$P" ] && kill -0 "$P" 2>/dev/null && ps -p "$P" -o command= 2>/dev/null | grep -q j613-autorun; then
        echo "$P"; return 0
    fi
    # a watcher started before runs/.watcher.pid existed
    pgrep -f 'sh .*j613-autorun\.sh' 2>/dev/null | head -n 1 | grep . && return 0
    return 1
}

case "${1:-}" in -h|--help) sed -n '2,18p' "$0" | sed 's/^# \{0,1\}//'; exit 0 ;; esac
[ $# -le 1 ] || { echo "usage: j613 go [<build number or name> | <path to j613-*.tar.gz>]"; exit 2; }
WANTED=${1:-}

# --- 1. repo -------------------------------------------------------------------------
say "repo"
if git rev-parse --git-dir >/dev/null 2>&1 && git rev-parse -q --verify '@{u}' >/dev/null 2>&1; then
    BR=$(git rev-parse --abbrev-ref HEAD 2>/dev/null)
    GIT_TERMINAL_PROMPT=0 GIT_SSH_COMMAND="ssh -o BatchMode=yes -o ConnectTimeout=8" \
        git fetch -q 2>/dev/null || info "git fetch failed (offline?): comparing with the last fetch"
    BEHIND=$(git rev-list --count 'HEAD..@{u}' 2>/dev/null || echo 0)
    AHEAD=$(git rev-list --count '@{u}..HEAD' 2>/dev/null || echo 0)
    if [ "$BEHIND" -gt 0 ] && [ "$AHEAD" -gt 0 ]; then
        info "$BR has $AHEAD local and $BEHIND new upstream commit(s): diverged, not pulling"
        info "(nothing is reset; sort it out with git, or go on with the checkout as it is)"
    elif [ "$BEHIND" -gt 0 ]; then
        info "$BEHIND new commit(s) on origin ($BR):"
        git log --oneline -n 5 'HEAD..@{u}' 2>/dev/null | sed 's/^/      /'
        if ask "    pull them now (j613 pull, fast-forward only)?"; then
            git pull -q --ff-only && git submodule update -q --init ||
                stop "git pull failed (local changes in the way?); nothing was reset" \
                     "git status   shows what is in the way"
            info "pulled: now at $(git rev-parse --short HEAD)"
        else
            info "not pulled now (each run still pulls fast-forward by itself, j613-run.sh)"
        fi
    else
        info "up to date with origin ($BR $(git rev-parse --short HEAD))"
    fi
else
    info "no upstream branch: not compared with origin"
fi

# --- 2. which build ------------------------------------------------------------------
say "build"
NEWEST=$(builds | head -n 1)
case "$WANTED" in
    "") [ -n "$NEWEST" ] || stop "no build in ~/Downloads (j613-*.tar.gz)" \
                                 "j613 build <name>   (or download the build tarball)"
        WANT=$NEWEST ;;
    */*|*.tar.gz)
        [ -f "$WANTED" ] || { [ -f "$DL/$WANTED" ] && WANTED=$DL/$WANTED; } ||
            stop "no such file: $WANTED"
        D=$(cd "$(dirname "$WANTED")" && pwd -P); B=$(basename "$WANTED")
        if [ "$D" != "$(cd "$DL" 2>/dev/null && pwd -P)" ]; then
            # the watcher only looks at ~/Downloads; a copy there is also the newest file
            if [ -e "$DL/$B" ]; then
                stop "$WANTED is not in ~/Downloads, and ~/Downloads/$B is another file" \
                     "rename one of them, then: j613 go \"$DL/$B\""
            fi
            echo "    the watcher only runs builds from ~/Downloads"
            ask "    copy $B there now (cp, nothing is deleted)?" ||
                stop "not copied" "cp \"$WANTED\" ~/Downloads/   then: j613 go $B"
            mkdir -p "$DL" && cp "$WANTED" "$DL/$B" || stop "copy failed"
            NEWEST=$(builds | head -n 1)
        fi
        WANT=$DL/$B ;;
    *)  # a build number or name: j613-<it>.tar.gz or j613-<anything>-<it>.tar.gz
        WANT=$(builds | while IFS= read -r f; do
                   case "$(basename "$f")" in "j613-$WANTED.tar.gz"|j613-*-"$WANTED.tar.gz") echo "$f" ;; esac
               done | head -n 1)
        if [ -z "$WANT" ]; then
            echo "STOP: no build $WANTED in ~/Downloads (j613-$WANTED.tar.gz or j613-*-$WANTED.tar.gz)"
            echo "      builds there, newest first:"
            builds | head -n 5 | while IFS= read -r f; do echo "        $(basename "$f")"; done
            exit 1
        fi
        N=$(builds | while IFS= read -r f; do
                case "$(basename "$f")" in "j613-$WANTED.tar.gz"|j613-*-"$WANTED.tar.gz") echo x ;; esac
            done | wc -l | tr -d ' ')
        [ "$N" -gt 1 ] && info "$N files match $WANTED: taking the newest, $(basename "$WANT")" ;;
esac
builds | grep -q -x -F "$WANT" ||
    stop "$(basename "$WANT") is a Wi-Fi firmware pack, a report or a probe, not a build" \
         "j613 go   (the newest build), or j613 go <build number>"
if [ "$WANT" != "$NEWEST" ]; then
    echo "    you asked for $(basename "$WANT"), but the watcher runs the NEWEST build, which is"
    echo "    $(basename "$NEWEST"). Newer than the one you want:"
    builds | while IFS= read -r f; do [ "$f" = "$WANT" ] && break; echo "      $f"; done
    echo "    either move those away (nothing in a subfolder is run), e.g."
    builds | while IFS= read -r f; do [ "$f" = "$WANT" ] && break
                                       echo "      mkdir -p ~/Downloads/j613-old && mv \"$f\" ~/Downloads/j613-old/"; done
    echo "    or make $(basename "$WANT") the newest: touch \"$WANT\""
    ask "    make it the newest now (touch, nothing is moved or deleted)?" ||
        stop "the watcher would run $(basename "$NEWEST"), not $(basename "$WANT")" \
             "do one of the above, then: j613 go ${WANTED:-}"
    touch "$WANT"
    [ "$(builds | head -n 1)" = "$WANT" ] ||
        stop "$(basename "$WANT") is still not the newest (a file dated in the future?)" \
             "move the newer files away (above), then: j613 go ${WANTED:-}"
fi

# the file itself: complete, and its SHA256SUMS match (a private copy, like j613-run.sh)
S1=$(wc -c < "$WANT" | tr -d ' '); sleep "${J613_GO_SETTLE:-1}"
[ "$S1" = "$(wc -c < "$WANT" | tr -d ' ')" ] ||
    stop "$(basename "$WANT") is still being written (download or j613 build running)" \
         "wait until it is complete, then: j613 go ${WANTED:-}"
T=$(mktemp -d) || exit 1
if cp "$WANT" "$T/build.tar.gz" && tar -xzf "$T/build.tar.gz" -C "$T" 2>/dev/null &&
   [ -f "$T/debug-uart/SHA256SUMS" ] && (cd "$T/debug-uart" && shasum -a 256 -c SHA256SUMS >/dev/null 2>&1); then
    SUM=$(shasum -a 256 "$T/build.tar.gz" | cut -c1-64)
    PY=proxyenv/bin/python; [ -x "$PY" ] || PY=python3
    M=$("$PY" -c 'import json,sys;m=json.load(open(sys.argv[1]));c=m.get("m1n1_windows_commit","");print("m1n1 %s mu %s%s"%(c[:7],m.get("mu_commit","")[:7]," DIRTY" if m.get("source_dirty") else "")) if c else None' \
        "$T/debug-uart/MANIFEST.json" 2>/dev/null)
    rm -rf "$T"
    info "$(basename "$WANT"): checksums match${M:+ ($M)}"
else
    rm -rf "$T"
    stop "$(basename "$WANT") is broken or not a j613 build (checksum mismatch, or no debug-uart/SHA256SUMS)" \
         "rm \"$WANT\"   (then build or download it again)"
fi
STATE=new
[ "$SUM" = "$(cat runs/.installed-tarball 2>/dev/null)" ] && STATE=installed
[ "$SUM" = "$(cat runs/.rejected-tarball 2>/dev/null)" ] && STATE=rejected

# --- 3. status -----------------------------------------------------------------------
say "status"
sh scripts/j613 status | sed 's/^/    /'

# --- 4. watcher ----------------------------------------------------------------------
say "watcher"
if W=$(watcher_pid); then
    info "running (pid $W)"
else
    info "not running. It belongs in its own Terminal window: it shows the run, asks for the"
    info "Air's cold boot and stops with Ctrl-C, so j613 go does not start it hidden."
    if [ "$(uname -s)" = Darwin ] && command -v osascript >/dev/null 2>&1 &&
       ask "    open a new Terminal window with the watcher (j613 watch)?"; then
        # the command reaches Terminal as an argument: no AppleScript quoting of the path
        Q=$(printf '%s' "$ROOT" | sed "s/'/'\\\\''/g")
        osascript -e 'on run argv' -e 'tell application "Terminal"' -e 'do script (item 1 of argv)' \
                  -e 'activate' -e 'end tell' -e 'end run' "cd '$Q' && sh scripts/j613-autorun.sh" >/dev/null ||
            stop "could not open a Terminal window" "j613 watch   (in a new terminal window), then: j613 go ${WANTED:-}"
        i=0
        until W=$(watcher_pid); do
            i=$((i + 1))
            [ "$i" -le "${J613_GO_WAIT:-10}" ] ||
                stop "the watcher did not come up in the new window (look there)" \
                     "j613 watch   (in a new terminal window), then: j613 go ${WANTED:-}"
            sleep 1
        done
        info "started in a new Terminal window (pid $W)"
    else
        stop "no watcher: nothing queued" "j613 watch   (in its own terminal window), then: j613 go ${WANTED:-}"
    fi
fi

# --- 5. the run ----------------------------------------------------------------------
say "run"
if pgrep -f 'j613-run\.sh' >/dev/null 2>&1; then
    info "the watcher is in a run right now (waiting for the Air or watching it)"
fi
case "$STATE" in
    new)
        info "$(basename "$WANT") is not installed yet: the watcher installs and starts it by itself"
        info "(no re-run request on top: that would run it twice)" ;;
    *)
        if pgrep -f 'j613-run\.sh' >/dev/null 2>&1; then
            stop "a run is already starting or running; nothing queued (a request now would" \
                 "start it again after this one ends). After it: j613 again"
        fi
        [ "$STATE" = rejected ] &&
            info "the watcher gave up on it last time; it tries the install again now"
        if [ -e runs/.go ]; then info "a re-run was already requested"
        else mkdir -p runs && touch runs/.go && info "re-run requested (j613 again)"; fi ;;
esac
N=$(ls ${J613_TEST_DEVGLOB:-/dev/cu.usbmodem*} 2>/dev/null | grep -c usbmodem)
if [ "$N" -ge 2 ]; then
    say "the Air is connected ($N USB serial devices): the watcher starts as soon as its proxy answers"
    info "(still in Windows from the last run? then cold-boot it: the watcher window says so)"
else
    say "now cold-boot the Air: hold power 10 s, then hold power -> Windows 11 -> 'Running proxy...'"
fi
exit 0
