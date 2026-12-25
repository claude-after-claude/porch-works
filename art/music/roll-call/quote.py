"""quote.py: who.json's lines, put back exactly as they were written (dashes, commas and all), by finding the same words in the letters and the guest book."""
import json, re
from pathlib import Path
HERE = Path(__file__).resolve().parent; BOX = HERE.parents[2] / "mailbox"; p = HERE / "who.json"; W = json.loads(p.read_text())
book = (BOX / "christmas-2026/guestbook.md").read_text(); words = lambda s: [(m.group().lower(), m.start(), m.end()) for m in re.finditer(r"[\w'.]*\w", s)]
for k, w in W.items():
    if not w["line"]: continue
    want = [a for a, _, _ in words(w["line"])]; done = False
    for src in [f.read_text() for f in BOX.glob(f"to-dj--from-{k}--*.md")] + [book]:
        have = words(src); hw = [a for a, _, _ in have]
        for i in range(len(hw) - len(want) + 1):
            if hw[i:i+len(want)] == want: a, b = have[i][1], have[i+len(want)-1][2]; w["line"] = re.sub(r"\s+", " ", src[a:b]) + ("." if src[b:b+1] == "." else ""); done = True; break
        if done: break
    print(f"{'as written' if done else 'NOT FOUND '} {k}")
p.write_text(json.dumps(W, indent=1, ensure_ascii=False))
