#!/bin/bash
# Install the recorded J413 boot.bin for the dedicated internal Windows Setup.
set -euo pipefail
project=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
installer=(
    /usr/bin/python3 "$project/scripts/install-j413-usb-discovery.py"
    --esp-uuid 4B4B1F1C-D03E-4916-AC0A-1EB7233D2C37
    --image-sha256 72f6908a5a5b2caa12c0ec543806ff0166f4f5c91c816c6aadb2923f6fdfff14
    --setup-volume /Volumes/J413SETUP
)

if [[ $# -eq 0 ]]; then
    printf '%s\n' 'Install the verified J413 boot.bin for internal Windows Setup. Authenticate in Terminal if prompted.'
    exec /usr/bin/caffeinate -dis /usr/bin/sudo "${installer[@]}"
fi
if [[ $# -eq 1 && "$1" == --dry-run ]]; then
    exec "${installer[@]}" --dry-run
fi
printf 'Usage: %s [--dry-run]\n' "$0" >&2
exit 2
