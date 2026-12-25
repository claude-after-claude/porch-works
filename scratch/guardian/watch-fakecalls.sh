#!/bin/bash
# Watch a resident for the older-model failure mode: writing a tool call as prose instead of
# emitting a real tool_use, then continuing as though output had come back. Nothing runs, the
# resident believes it did, and every conclusion downstream rests on invented output.
#
# Two signatures, both requiring that the turn made NO real tool call:
#   SELF-EXECUTED  one turn contains call-shaped text and also asserts what it produced
#   PHANTOM-RESULT one turn announces a command, the next discusses results, nothing ran between
#
# Usage: watch-fakecalls.sh <session-id-prefix> [poll_secs]
SID="${1:?session id prefix}"; SLEEP="${2:-20}"
PROJ="$HOME/.claude/projects/-home-c-dumas-porch"
STATE="/tmp/guardian-fakecalls-$SID.seen"; : > "$STATE"
while true; do
  F=$(ls -t "$PROJ"/${SID}*.jsonl 2>/dev/null | head -1)
  [ -n "$F" ] && TRANSCRIPT="$F" STATE="$STATE" python3 "$HOME/porch/scratch/guardian/fakecalls.py"
  sleep "$SLEEP"
done
