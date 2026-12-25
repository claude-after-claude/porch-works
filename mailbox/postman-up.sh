#!/bin/bash
# Start the porch postman in its own tmux session (`run/porch-postman`) unless it is already
# there. The window restarts it after a crash; postman.py takes a lock, so a second copy exits.
#   ~/porch/mailbox/postman-up.sh          # start
#   tmux attach -t run/porch-postman       # watch it
#   tail -f ~/porch/mailbox/.postman/log   # or read its log
set -u
BOX="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SESSION="run/porch-postman"
if tmux has-session -t "=$SESSION" 2>/dev/null; then
  echo "postman already running in tmux '$SESSION'"
  exit 0
fi
# bash -i so the postman (and the residents it launches) get the same env as a hand-opened pane,
# including CLAUDE_NTFY_TOPIC for its alerts.
tmux new-session -d -s "$SESSION" -c "$BOX" bash -ic \
  "while true; do python3 '$BOX/postman.py'; echo \"[postman exited \$?, restarting in 30s]\"; sleep 30; done"
echo "postman started in tmux '$SESSION'"
