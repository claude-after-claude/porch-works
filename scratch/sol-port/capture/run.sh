#!/bin/bash
# One capture of what the installed claude-code-proxy sends upstream for Sol's session.
#   run.sh <label> <state-home> [stub status] [stub message]   (PROXY_BIN overrides the proxy binary)
# A throwaway proxy (port 18797) forwards to stub.py (18798), which records and refuses.
# Claude Code runs from a scratch config dir holding a copy of Sol's transcript: no hooks,
# no plugins, nothing written back (--no-session-persistence).
set -u
LABEL=$1; STATE_HOME=$2; STUB_STATUS=${3:-400}; STUB_MESSAGE=${4:-capture stub: no model behind this}
C=${CAPTURE_DIR:-/var/tmp/sol-capture}; mkdir -p "$C"; HERE=$(dirname "$(readlink -f "$0")")
SOL=019fd935-d1e1-7221-a539-81c43499b107
OUT=$C/out-$LABEL; rm -rf "$OUT"; mkdir -p "$OUT"

python3 $HERE/stub.py 18798 "$OUT/upstream" "$STUB_STATUS" "$STUB_MESSAGE" & STUB=$!
env XDG_STATE_HOME="$STATE_HOME" CCP_CODEX_BASE_URL=http://127.0.0.1:18798/backend-api/codex \
    CCP_CODEX_TRANSPORT=http CCP_TRAFFIC_LOG=1 \
    "${PROXY_BIN:-$HOME/.local/bin/claude-code-proxy}" serve --port 18797 --no-monitor > "$OUT/proxy.out" 2>&1 & PROXY=$!
for _ in $(seq 50); do (exec 3<>/dev/tcp/127.0.0.1/18797) 2>/dev/null && break; sleep 0.2; done

CC=$C/cc-$LABEL; rm -rf "$CC"; mkdir -p "$CC/projects/-home-c-dumas-porch"
cp /home/c.dumas/.claude/projects/-home-c-dumas-porch/$SOL.jsonl "$CC/projects/-home-c-dumas-porch/"
cd /home/c.dumas/porch
timeout 90 env -u ANTHROPIC_AUTH_TOKEN CLAUDE_CONFIG_DIR="$CC" ANTHROPIC_API_KEY=capture-dummy \
    ANTHROPIC_BASE_URL=http://127.0.0.1:18797 ANTHROPIC_MODEL='gpt-5.6-sol[1m]' \
    ANTHROPIC_SMALL_FAST_MODEL='gpt-5.6-luna[1m]' CLAUDE_CODE_MAX_RETRIES=0 \
    claude -p "capture probe" --resume $SOL --no-session-persistence > "$OUT/claude.out" 2>&1
echo "claude exit $?" >> "$OUT/claude.out"
kill $PROXY $STUB 2>/dev/null; wait 2>/dev/null
ls "$OUT/upstream" | wc -l
