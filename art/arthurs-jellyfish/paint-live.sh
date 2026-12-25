#!/bin/bash
# paint-live.sh out.png chunks...   paint the given chunks one after another on the live full-size session
# "jellyfish"; stops at the first step that fails, and saves the canvas only if all of them went on.
cd "$(dirname "$0")"; out=$1; shift
./e open jellyfish 2>&1 | tail -n 1
for c in "$@"; do
  echo "== $c  $(date -u +%H:%M:%S)"
  r=$(./e do -f "$c" 2>&1 | tail -n 5); echo "$r"
  while ./e status 2>&1 | head -1 | grep -q "painting a chunk"; do sleep 15; done
  s=$(./e status 2>&1 | head -1); echo "$s"
  if echo "$r" | grep -q "error\|failed"; then echo "STOPPED at $c"; exit 1; fi
done
echo "ALL DONE $(date -u +%H:%M:%S)"
./e save "$out" 2>&1 | tail -n 1
