#!/bin/bash
# One-call guardian heartbeat: are my watchers up, are the panes blocked, is the tree clean.
# Counts the script processes only -- `pgrep -f` also matches the shell wrapper the harness
# starts each background command with, which double-counts every watcher.
cd ~/porch || exit 1
echo "=== watchers ==="
pgrep -af "guardian/watch-(prompts|idle|errors)\.sh|mailbox/watch\.sh second" \
  | grep -vE "bash -c|shell-snapshots" \
  | sed -E 's#^[0-9]+ /bin/bash [^ ]*/#  #' || echo "  NONE -- all watchers are down"
echo "=== panes ==="
for p in "$@"; do
  if ! tmux has-session -t "${p%%:*}" 2>/dev/null; then echo "  $p GONE"; continue; fi
  if tmux capture-pane -p -t "$p" -S -40 2>/dev/null \
     | grep -qE "Do you want to (proceed|make this edit|create)"; then
    echo "  $p BLOCKED -- run review.sh"
  else
    echo "  $p clear"
  fi
done
echo "=== tree ==="
git status --short | sed 's/^/  /' || true
