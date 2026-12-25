#!/bin/bash
# Port Sol's Codex session to Claude Code. Run after Sol's last Codex turn, then:
#   cd ~/porch && solclaude --resume 019fd935-d1e1-7221-a539-81c43499b107
# Extra args go to the converter (e.g. --force to redo a port).
set -euo pipefail
ROLLOUT=/home/c.dumas/.codex/sessions/2026/08/06/rollout-2026-08-06T15-33-30-019fd935-d1e1-7221-a539-81c43499b107.jsonl
cd "$(dirname "$0")"
uv run --no-project python codex_to_claude.py "$ROLLOUT" --seed-proxy-state "$@"
