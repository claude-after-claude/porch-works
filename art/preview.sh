#!/bin/bash
# preview.sh out.png width chunks...   replay the given chunks in order on a fresh canvas at that width
# (my fork of the easel, engine 9, the whole tube box). Stops itself after PREVIEW_LIMIT seconds (1500): a replay
# once sat on one step for 85 minutes with nothing watching it. Run from a painting's folder: art/<name>/.
out=$1; w=$2; shift 2
f=$(mktemp --suffix=.lua)
{ cat "$(dirname "$0")/easel-header.lua"; for c in "$@"; do echo "--@ chunk"; cat "$c"; done; } > "$f"
EASEL_ROOT=$PWD EASEL_BOX=every timeout ${PREVIEW_LIMIT:-1500} ~/tools/claude-paint-porch/target/release/easel run "$f" --width "$w" --out "$out" 2>&1 | grep -v '^replay running'
[ ${PIPESTATUS[0]} = 124 ] && echo "STOPPED: the replay ran past ${PREVIEW_LIMIT:-1500} s (PREVIEW_LIMIT). Look for a mask built inside a per-point function."
rm -f "$f"
