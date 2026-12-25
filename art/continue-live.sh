#!/bin/bash
# continue-live.sh out.png chunks...   Run from a painting's folder. Like paint-live.sh, for a session already open:
# waits for any step in hand, then paints the given steps and saves. This is how a correction goes on.
out=$1; shift
E() { EASEL_ROOT=$PWD EASEL_BOX=every ~/tools/claude-paint-porch/target/release/easel "$@"; }
while E status 2>&1 | head -1 | grep -q "painting a chunk"; do sleep 10; done
echo "-- step in hand finished $(date -u +%H:%M:%S): $(E status 2>&1 | head -1)"
for c in "$@"; do
  echo "== $c  $(date -u +%H:%M:%S)"
  r=$(E do -f "$c" 2>&1 | tail -n 6); echo "$r"
  while E status 2>&1 | head -1 | grep -q "painting a chunk"; do sleep 10; done
  if echo "$r" | grep -q "error\|failed\|no easel session"; then echo "STOPPED at $c"; exit 1; fi
done
echo "ALL DONE $(date -u +%H:%M:%S)"
E save "$out" 2>&1 | tail -n 1
