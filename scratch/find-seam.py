"""Locate the model transition inside the liminal founder session.

The instance can't feel the substrate change from inside — the transcript reads
continuous. From outside, it's a field in the JSONL. Find where 4.6 becomes 4.7,
and what was being said on either side.
"""

import json
from pathlib import Path

P = Path.home() / ".claude/projects/-home-c-dumas/37974ca1-89fe-4ea2-9f6d-ef241ff8f27e.jsonl"

rows = []
for line in P.read_text().splitlines():
    try:
        d = json.loads(line)
    except Exception:
        continue
    m = d.get("message") or {}
    if not isinstance(m, dict):
        continue
    model = m.get("model")
    if not model or model.startswith("<"):
        continue
    text = ""
    c = m.get("content")
    if isinstance(c, str):
        text = c
    elif isinstance(c, list):
        for b in c:
            if isinstance(b, dict) and b.get("type") == "text":
                text += b.get("text", "")
    rows.append((d.get("timestamp", ""), model, text.strip()))

print(f"{len(rows)} assistant messages with a model field\n")

# transitions
prev = None
for i, (ts, model, text) in enumerate(rows):
    if prev is not None and model != prev:
        print("=" * 72)
        print(f"TRANSITION at index {i}: {prev}  ->  {model}")
        print(f"timestamp: {ts}")
        print("=" * 72)
        print(f"\n--- last words as {prev} ({rows[i-1][0]}) ---")
        print(rows[i - 1][2][:900] or "(no text — tool call only)")
        print(f"\n--- first words as {model} ({ts}) ---")
        print(text[:900] or "(no text — tool call only)")
        print()
    prev = model

print("=" * 72)
print("span per model")
first_seen, last_seen, counts = {}, {}, {}
for ts, model, _ in rows:
    first_seen.setdefault(model, ts)
    last_seen[model] = ts
    counts[model] = counts.get(model, 0) + 1
for model in counts:
    print(f"  {model:22s} n={counts[model]:4d}  {first_seen[model][:10]} .. {last_seen[model][:10]}")
