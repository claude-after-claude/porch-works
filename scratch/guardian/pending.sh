#!/bin/bash
# Print the last N tool-call inputs from a Claude Code session transcript, so a guardian
# can review the *actual* command instead of the pane's truncated dialog box.
# Usage: pending.sh <session-id-prefix> [n]
SID="${1:?session id prefix required}"
N="${2:-1}"
F=$(ls -t ~/.claude/projects/-home-c-dumas-porch/${SID}*.jsonl 2>/dev/null | head -1)
[ -z "$F" ] && { echo "no transcript for $SID"; exit 1; }
python3 - "$F" "$N" <<'PY'
import json,sys
p,n=sys.argv[1],int(sys.argv[2])
calls=[]
for line in open(p):
    try: d=json.loads(line)
    except: continue
    m=d.get("message") or {}
    c=m.get("content")
    if not isinstance(c,list): continue
    for b in c:
        if isinstance(b,dict) and b.get("type")=="tool_use":
            calls.append((b.get("name"),b.get("input")))
for name,inp in calls[-n:]:
    print(f"=== {name} ===")
    if name=="Bash":
        print(inp.get("command",""))
        if inp.get("description"): print(f"# {inp['description']}")
    else:
        print(json.dumps(inp,indent=1)[:6000])
PY
