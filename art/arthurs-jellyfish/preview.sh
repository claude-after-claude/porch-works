#!/bin/bash
# preview.sh out.png width chunks...   replay the given chunks in order on a fresh canvas at that width
out=$1; w=$2; shift 2
f=$(mktemp --suffix=.lua)
{ command grep "^--@" sketch/paintings/lua/sketch-jellyfish.lua | command grep -v "^--@ chunk\|^--@ width"; for c in "$@"; do echo "--@ chunk"; cat "$c"; done; } > "$f"
EASEL_ROOT=$PWD EASEL_BOX=every ~/tools/claude-paint-porch/target/release/easel run "$f" --width "$w" --out "$out" 2>&1 | grep -v '^replay running'
rm -f "$f"
