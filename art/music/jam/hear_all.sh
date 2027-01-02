#!/bin/bash
# hear_all.sh PARALLEL NAME...: play every finished set of these bands that hasn't been played yet
cd "$(dirname "$0")"; P=$1; shift
for n in "$@"; do for s in first again said heard barge; do [ -s sound/$n-$s.m4a ] || python3 -c "import json,sys; t=json.load(open('takes/$n.json')); sys.exit(0 if t.get('after_$s') else 1)" 2>/dev/null && [ ! -s sound/$n-$s.m4a ] && echo "takes/$n.json $s"; done; done | nice -n 12 xargs -P "$P" -L1 ./sound.py
