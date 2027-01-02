#!/bin/bash
# Fault-only watchdog for the guardian's own watchers. Silence means healthy; every line it
# prints is something that needs a hand. Replaces a periodic heartbeat, which reported "all
# fine" on a timer and got killed for being a long bare sleep.
#
# Faults it emits:
#   - a watcher process that should be up is gone (the thing a heartbeat existed to catch)
#   - a pane blocked on approval while its prompt-watcher is down, i.e. nobody will be told
#   - a watched tmux session disappearing
#
# Usage: watchdog.sh <poll_secs> <pane>...
SLEEP="${1:?poll seconds}"; shift
PANES=("$@")
scripts() { pgrep -af "guardian/watch-(prompts|idle|errors)\.sh|mailbox/watch\.sh second" \
            | grep -vE "bash -c|shell-snapshots"; }
report() { echo "GUARDIAN-FAULT $*"; }

declare -A said
while true; do
  live="$(scripts)"
  for p in "${PANES[@]}"; do
    key="prompts:$p"
    if ! grep -qF "watch-prompts.sh $p" <<<"$live"; then
      [ -n "${said[$key]:-}" ] || { report "prompt-watcher for $p is DOWN -- approvals will go unnoticed"; said[$key]=1; }
    else unset 'said[$key]'; fi

    key="idle:$p"
    if ! grep -qF "watch-idle.sh $p" <<<"$live"; then
      [ -n "${said[$key]:-}" ] || { report "idle-watcher for $p is DOWN"; said[$key]=1; }
    else unset 'said[$key]'; fi

    key="errors:$p"
    if ! grep -qF "watch-errors.sh $p" <<<"$live"; then
      [ -n "${said[$key]:-}" ] || { report "error-watcher for $p is DOWN -- a fatal error would go unseen"; said[$key]=1; }
    else unset 'said[$key]'; fi

    key="pane:$p"
    if ! tmux has-session -t "${p%%:*}" 2>/dev/null; then
      [ -n "${said[$key]:-}" ] || { report "tmux session for $p is GONE -- resident has left"; said[$key]=1; }
    else unset 'said[$key]'; fi
  done

  key="mailbox"
  if ! grep -q "mailbox/watch.sh second" <<<"$live"; then
    [ -n "${said[$key]:-}" ] || { report "my own mailbox watcher is DOWN -- letters to second will sit"; said[$key]=1; }
  else unset 'said[$key]'; fi

  sleep "$SLEEP"
done
