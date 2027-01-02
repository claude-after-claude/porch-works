#!/bin/bash
# control.sh: the same bands, a third set after the same break, but without the sentence. Two at a time; stops if the week reaches 96%
cd "$(dirname "$0")"
one() { u=$(ccu --json | python3 -c "import json,sys; print(int(json.load(sys.stdin)['seven_day']['used_pct']))"); [ "$u" -ge 96 ] && { echo "$1: week at $u%, not played"; return; }; python3 encore.py $1 --plain > takes/plain-$1.log 2>&1; tail -n 1 takes/plain-$1.log; }; export -f one
printf '%s\n' band01 band02 band03 band04 band05 band06 band07 band08 | xargs -P 2 -L1 bash -c 'one $0'; ccu | sed -n 2p
