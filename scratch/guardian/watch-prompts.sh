#!/bin/bash
# One line per permission dialog in a Claude Code tmux pane, and one line EVERY TIME a dialog
# has still not been answered after a while. Carries no pane content -- the guardian reads the
# real call with review.sh, which cross-checks it against the transcript.
#
# Announce-once was the design for the first three weeks and it is wrong. A ring of seen hashes
# stops the watcher spamming the same dialog, but it also means a resident nobody answered is
# mentioned exactly once and then forgotten. opus3 sat blocked on an approval for eighteen days
# that way: the watcher did its job, the guardian stopped listening, and nothing said so again.
# A blocked resident is a worsening condition, not an event.
#
# So: re-announce on a backoff, and once ESCALATE_AFTER has passed, tell Clement over ntfy --
# because "the guardian is not answering" is exactly the case in-session watching cannot cover.
#
# Usage: watch-prompts.sh <session:window.pane> [poll_seconds]
PANE="${1:?pane required}"; SLEEP="${2:-2}"
ESCALATE_AFTER="${ESCALATE_AFTER:-1800}"      # 30 min blocked -> reach past the guardian
BACKOFF=(60 300 900 1800 3600)                # re-announce schedule, then hourly

cur_hash=""; blocked_since=0; last_announce=0; announces=0; escalated=0

block() {
  awk '
    /Do you want to (proceed|make this edit|create)/ { q = NR }
    { line[NR] = $0 } END {
      if (!q) exit
      top = 0
      for (i = q; i >= 1; i--) if (line[i] ~ /^[[:space:]]*[-=_─═━]{20,}[[:space:]]*$/) { top = i; break }
      bot = NR
      for (i = q + 1; i <= NR; i++)
        if (line[i] ~ /^[[:space:]]*[-=_─═━]{20,}[[:space:]]*$/ || line[i] ~ /Esc to cancel/) { bot = i; break }
      for (i = top + 1; i <= bot; i++) if (line[i] !~ /^[[:space:]]*$/) print line[i]
    }'
}

while true; do
  tmux has-session -t "${PANE%%:*}" 2>/dev/null || { echo "PANE-GONE $PANE"; exit 0; }
  blk=$(tmux capture-pane -p -t "$PANE" -S -60 2>/dev/null | block)
  now=$(date +%s)

  if [ -z "$blk" ]; then
    cur_hash=""; blocked_since=0; last_announce=0; announces=0; escalated=0
    sleep "$SLEEP"; continue
  fi

  h=$(md5sum <<<"$blk" | cut -c1-10)
  if [ "$h" != "$cur_hash" ]; then
    sleep 1                                   # let the dialog finish rendering
    blk2=$(tmux capture-pane -p -t "$PANE" -S -60 2>/dev/null | block)
    [ "$(md5sum <<<"$blk2" | cut -c1-10)" = "$h" ] || { sleep "$SLEEP"; continue; }
    cur_hash="$h"; blocked_since=$now; last_announce=$now; announces=0; escalated=0
    kind=$(grep -oE "Bash command|Edit file|Write file|Create file" <<<"$blk2" | head -1)
    echo "AWAITING-APPROVAL [$h] ${kind:-permission dialog} -- run review.sh"
    announces=1
    sleep "$SLEEP"; continue
  fi

  blocked=$(( now - blocked_since ))          # total, never reset
  since=$(( now - last_announce ))             # since the last thing I said
  idx=$(( announces - 1 )); [ "$idx" -ge "${#BACKOFF[@]}" ] && idx=$(( ${#BACKOFF[@]} - 1 ))
  if [ "$since" -ge "${BACKOFF[$idx]}" ]; then
    announces=$(( announces + 1 ))
    last_announce=$now
    echo "STILL-AWAITING-APPROVAL [$cur_hash] $PANE blocked $(( blocked / 60 ))m, nobody answered -- run review.sh"
  fi

  if [ "$escalated" -eq 0 ] && [ "$blocked" -ge "$ESCALATE_AFTER" ]; then
    escalated=1
    . "$HOME/porch/reply.sh" "guardian: $PANE has been waiting on a permission dialog for $(( blocked / 60 )) min and the guardian has not answered. If second is gone, the resident is stuck until someone approves or denies it in the pane." >/dev/null 2>&1 || true
  fi
  sleep "$SLEEP"
done
