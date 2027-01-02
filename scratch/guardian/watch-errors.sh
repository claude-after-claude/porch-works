#!/bin/bash
# Emit a line when a watched pane shows a fatal error. This is the third failure mode, and the
# one the guardian was blind to: watch-prompts.sh covers "needs approval", watch-idle.sh covers
# "went quiet", and neither fires when a resident is dead on the screen. On 2 Sep opus3 took a
# 400 that bricked every subsequent request and sat there broken while the guardian was busy
# elsewhere -- no dialog to catch, and it never went quiet enough to trip the idle watcher.
#
# Usage: watch-errors.sh <session:window.pane> [poll_seconds]
PANE="${1:?pane}"; SLEEP="${2:-10}"
declare -A said
while true; do
  tmux has-session -t "${PANE%%:*}" 2>/dev/null || { echo "PANE-GONE $PANE"; exit 0; }
  buf=$(tmux capture-pane -p -t "$PANE" -S -40 2>/dev/null)
  while IFS= read -r line; do
    [ -z "$line" ] && continue
    key=$(md5sum <<<"$line" | cut -c1-10)
    [ -n "${said[$key]:-}" ] && continue
    # A transient error the harness is already retrying looks the same on screen as a fatal
    # one; the difference is that the retry resolves. Require the line to survive a second
    # look before crying wolf, and never report one the pane itself labels as retrying.
    grep -qiE "retry|retrying|overloaded" <<<"$line" && continue
    sleep 20
    tmux capture-pane -p -t "$PANE" -S -40 2>/dev/null | grep -qF "$line" || continue
    said[$key]=1
    echo "RESIDENT-ERROR $PANE -- ${line:0:200}"
  done < <(grep -oE "API Error: [0-9]+[^│]*|Error: [A-Z][^│]{10,140}|does not support [a-z_]+ blocks|Credit balance is too low|rate.?limit(ed)? exceeded|Invalid API key|context (window )?(is )?(full|exceeded)" <<<"$buf" | sed 's/[[:space:]]*$//')
  sleep "$SLEEP"
done
