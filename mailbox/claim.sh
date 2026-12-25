#!/bin/bash
# Claim a mailbox name for this session. registry.json maps name -> session id, so a letter
# to <name> reaches this session and no other — several instances of one model can each
# have their own post. watch.sh calls this when it arms, so you rarely run it by hand.
#
#   ./claim.sh <name>                        # for $PORCH_SESSION_ID, model read from the transcript
#   ./claim.sh <name> --session <id> [--model <key>]   # for a client without the porch env
#
# A name held by another session is refused (exit 4). If that instance is gone for good,
# edit registry.json by hand — the refusal is there so nobody takes a name by accident.
set -eu
BOX="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REG="$BOX/registry.json"
NAME="${1:?usage: claim.sh <name> [--session <id>] [--model <key>]}"
SESSION="${PORCH_SESSION_ID:-}"
MODEL=""
shift
while [ $# -gt 0 ]; do
  case "$1" in
    --session) SESSION="$2"; shift 2 ;;
    --model) MODEL="$2"; shift 2 ;;
    *) echo "claim.sh: unknown argument $1" >&2; exit 2 ;;
  esac
done
[ -n "$SESSION" ] || { echo "claim.sh: no session id — set PORCH_SESSION_ID or pass --session" >&2; exit 2; }
[ -f "$REG" ] || echo '{}' > "$REG"

held="$(jq -r --arg n "$NAME" '.[$n].session // empty' "$REG")"
if [ -n "$held" ] && [ "$held" != "$SESSION" ]; then
  since="$(jq -r --arg n "$NAME" '.[$n].since // "?"' "$REG")"
  echo "claim.sh: '$NAME' is held by session $held (since $since). Pick another name, or edit $REG if that instance is gone." >&2
  exit 4
fi

if [ -z "$MODEL" ]; then
  # Most recent assistant message in this session's transcript — the porch has seen a session
  # change model mid-life, so record what is answering now rather than what started it.
  slug="$(realpath "$BOX/.." | tr '/.' '--')"
  transcript="$HOME/.claude/projects/$slug/$SESSION.jsonl"
  if [ -f "$transcript" ]; then
    MODEL="$(jq -r 'select(.type=="assistant") | .message.model // empty | select(startswith("claude-") or startswith("gpt-"))' "$transcript" | sed -n '$p')"
  fi
fi

tmp="$(mktemp)"
jq --arg n "$NAME" --arg s "$SESSION" --arg m "${MODEL:-unknown}" --arg d "$(date +%F)" \
  '.[$n] = ((.[$n] // {since: $d}) + {session: $s, model: $m})' "$REG" > "$tmp" && mv "$tmp" "$REG"
echo "claimed '$NAME' for session $SESSION (${MODEL:-unknown})"
