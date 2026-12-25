#!/usr/bin/env python3
"""For each captured upstream request: model, input size, whether the compaction marker text
and/or a native compaction item is in the input, and the first few input items."""
import json
import sys
from pathlib import Path

MARKER = "[Codex compaction marker"
for f in sorted(Path(sys.argv[1]).glob("*.json")):
    rec = json.loads(f.read_text())
    try:
        body = json.loads(rec["body"])
    except json.JSONDecodeError:
        print(f.name, rec["path"], "non-JSON body")
        continue
    items = body.get("input") or []
    kinds = [i.get("type", "?") + ("/" + i["role"] if "role" in i else "") for i in items]
    text = json.dumps(items)
    print(f"{f.name} {rec['path']} model={body.get('model')} items={len(items)} "
          f"marker_text={MARKER in text} compaction_items={kinds.count('compaction')}")
    for i in items[:4]:
        t = json.dumps(i)
        print("    ", t[:160].replace("\n", " "))
