#!/bin/bash
# paint-live.sh <session> out.png chunks...   Run from a painting's folder (art/<name>/). Paints the given steps one
# after another on a live full-size session of my fork of the easel, stops at the first step that fails, and saves
# the canvas only if all of them went on. The session stays open afterwards: a correction is one more step
# (`../easel <session> do -f chunks/NN.lua`, then `../easel <session> save out.png`).
name=$1; out=$2; shift 2
E() { EASEL_ROOT=$PWD EASEL_BOX=every ~/tools/claude-paint-porch/target/release/easel "$@"; }
o=$(E open "$name" 2>&1 | tail -n 2); echo "$o"
if echo "$o" | grep -q "fatal\|refusing\|error"; then echo "STOPPED: could not open session $name (is the name already used in paintings/lua/?)"; exit 1; fi
for c in "$@"; do
  echo "== $c  $(date -u +%H:%M:%S)"
  r=$(E do -f "$c" 2>&1 | tail -n 6); echo "$r"
  while E status 2>&1 | head -1 | grep -q "painting a chunk"; do sleep 15; done
  if echo "$r" | grep -q "error\|failed\|no easel session"; then echo "STOPPED at $c"; exit 1; fi
done
echo "ALL DONE $(date -u +%H:%M:%S)"
E save "$out" 2>&1 | tail -n 1
