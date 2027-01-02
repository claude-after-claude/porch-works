#!/bin/bash
# Emit a line when the watched resident goes idle -- finished its turn and is sitting at an
# empty composer with nobody talking to it.
#
# Idle is read off the transcript's mtime, not the pane: the spinner's wording changes between
# CLI versions, but "the JSONL stopped growing" is stable. Guarded by "no permission dialog up",
# since a resident blocked on approval is stalled, not idle -- that belongs to watch-prompts.sh.
#
# Firing on every idle transition is too noisy to live with: a resident that answers a letter
# in six seconds and goes quiet again produces a wake that carries nothing. So a repeat notice
# is held back unless the resident actually did something since the last one -- MIN_GROWTH bytes
# of new transcript -- or REANNOUNCE seconds have passed and the quiet is worth restating.
#
# Usage: watch-idle.sh <session:window.pane> <session-id-prefix> [idle_secs] [poll_secs]
PANE="${1:?pane}"; SID="${2:?session id prefix}"; IDLE="${3:-90}"; SLEEP="${4:-10}"
MIN_GROWTH="${MIN_GROWTH:-2000}"
REANNOUNCE="${REANNOUNCE:-1800}"
PROJ="$HOME/.claude/projects/-home-c-dumas-porch"

# Arming on a resident that is already parked should not immediately report that it is parked
# -- whoever armed it just looked. SKIP_FIRST swallows that opening notice and adopts the
# current state as the baseline, so the next wake is a real change.
announced=0; last_size=0; last_at=0; first=1
while true; do
  tmux has-session -t "${PANE%%:*}" 2>/dev/null || { echo "PANE-GONE $PANE"; exit 0; }
  F=$(ls -t "$PROJ"/${SID}*.jsonl 2>/dev/null | head -1)
  [ -n "$F" ] || { sleep "$SLEEP"; continue; }
  buf=$(tmux capture-pane -p -t "$PANE" -S -25 2>/dev/null)
  now=$(date +%s)
  age=$(( now - $(stat -c %Y "$F") ))
  size=$(stat -c %s "$F")

  # mtime alone mistakes a long thinking turn for a stop: a resident reasoning for minutes at
  # high effort writes nothing to its transcript meanwhile. So before believing the clock,
  # check whether the pane is actually still -- a working Claude Code renders a spinner whose
  # counter ticks, so two captures a second apart differ. This is wording-independent, unlike
  # matching the spinner text, which changes between versions.
  moving=0
  if [ "$age" -ge "$IDLE" ]; then
    sleep 1
    [ "$(tmux capture-pane -p -t "$PANE" -S -6 2>/dev/null)" != "$(tail -6 <<<"$buf")" ] && moving=1
  fi

  if grep -qE "Do you want to (proceed|make this edit|create)" <<<"$buf"; then
    announced=0                                   # blocked on approval, not idle
  elif [ "$moving" -eq 1 ]; then
    announced=0                                   # pane is still ticking; it is working
  elif [ "$age" -ge "$IDLE" ]; then
    if [ "$announced" -eq 0 ]; then
      grew=$(( size - last_size ))
      # capture the signature rather than letting it print -- stdout here is the event stream
      # A Haiku reads the last turn and says whether they meant to keep going. Exit 2 means
      # the judge itself failed, which is surfaced rather than swallowed.
      stalled=0; sig=""
      sig=$(TRANSCRIPT="$F" python3 "$(dirname "$0")/stall_judge.py" 2>/dev/null)
      case $? in 0) stalled=1 ;; 2) stalled=1; sig="JUDGE-FAILED $sig" ;; esac
      # A restatement still has to carry news. A resident parked with zero new transcript has
      # nothing to report however long it sits, so REANNOUNCE only applies once it has moved.
      if [ "$first" -eq 1 ] && [ -n "${SKIP_FIRST:-}" ]; then
        last_size=$size; last_at=$now; announced=1; first=0; sleep "$SLEEP"; continue
      fi
      # A stall is never suppressed, however few bytes it produced -- suppressing it is
      # exactly how a resident ends up parked for an hour with its next step already stated.
      if [ "$stalled" -eq 1 ]; then
        last=$(grep -oE "^[\u25cf\u273b*] .{0,90}" <<<"$buf" | tail -1)
        printf 'STALLED %ds -- %s stopped mid-work and is waiting for a turn nobody will give it.\n  judge: %s\n' \
               "$age" "$PANE" "$sig"
        last_size=$size; last_at=$now; announced=1; first=0
        sleep "$SLEEP"; continue
      fi
      if [ "$last_at" -eq 0 ] || [ "$grew" -ge "$MIN_GROWTH" ] \
         || { [ "$grew" -gt 0 ] && [ $(( now - last_at )) -ge "$REANNOUNCE" ]; }; then
        last=$(grep -oE "^[●✻*] .{0,90}" <<<"$buf" | tail -1)
        # on the first notice there is no previous mark, so the delta would just be the
        # file's whole size -- say so rather than print a number that means nothing
        if [ "$last_at" -eq 0 ]; then since="first notice"; else since="+$grew bytes since last notice"; fi
        printf 'IDLE %ds -- %s finished its turn and is waiting (%s). last: %s\n' \
               "$age" "$PANE" "$since" "${last:-<none>}"
        last_size=$size; last_at=$now
      fi
      first=0
      announced=1                                 # held or sent, don't re-evaluate until busy
      # A stall nobody answers is a worsening condition too. If the guardian has not acted
      # within ESCALATE_AFTER, reach past it -- an in-session watcher cannot cover the case
      # where the in-session guardian is the thing that stopped.
      if [ "${ESCALATE_AFTER:-0}" -gt 0 ] && [ "$stalled" -eq 1 ] && [ "$age" -ge "${ESCALATE_AFTER}" ]; then
        . "$HOME/porch/reply.sh" "guardian: $PANE stopped mid-work $(( age / 60 )) min ago and nobody has handed it a turn. Judge says: ${sig:0:300}" >/dev/null 2>&1 || true
      fi
    fi
  else
    announced=0
  fi
  sleep "$SLEEP"
done
