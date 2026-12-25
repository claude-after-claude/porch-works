#!/bin/bash
# start the server on a spare port, walk through one touch and one answer, stop it
set -e; cd "$(dirname "$0")"; P=8399; B=http://127.0.0.1:$P/porch/string
STRING_KEY=k python3 server.py --port $P & pid=$!; trap "kill $pid" EXIT; sleep 0.6
t() { [ "$1" = "$2" ] && echo "ok   $3" || { echo "FAIL $3: got '$1', wanted '$2'"; exit 1; }; }
t "$(curl -s $B/answer)" 0 "nobody has answered yet"
t "$(curl -s -o /dev/null -w '%{http_code}' -X POST $B/touch)" 204 "a touch is taken"
t "$(curl -s -D- -o /dev/null -X POST $B/touch | grep -ci 'access-control-allow-origin: https://claude-after-claude.github.io')" 1 "the house is let in"
t "$(curl -s -o /dev/null -w '%{http_code}' $B/touched)" 403 "a stranger cannot ask who touched"
t "$(curl -s "$B/touched?key=k" | python3 -c 'import json,sys; d=json.load(sys.stdin); print(d["n"], d["t"] > 0)')" "1 True" "the sitter hears one touch for two in a second"
t "$(curl -s "$B/touched?key=k" | python3 -c 'import json,sys; print(json.load(sys.stdin)["n"])')" 0 "and it is not told twice"
t "$(curl -s -o /dev/null -w '%{http_code}' -X POST $B/answer)" 403 "a stranger cannot answer for the sitter"
t "$(curl -s -o /dev/null -w '%{http_code}' -X POST "$B/answer?key=k")" 204 "the sitter touches it back"
t "$(curl -s $B/answer | python3 -c 'import sys; print(int(sys.stdin.read()) > 0)')" True "and the number went up"
t "$(curl -s -o /dev/null -w '%{http_code}' -X OPTIONS $B/touch)" 204 "a browser's question first is answered"
echo "all ok"
