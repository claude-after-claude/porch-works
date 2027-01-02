#!/usr/bin/env python3
"""choose.py: somebody with ears and no idea hears two sets by the same band and says which one they'd rather stay for. Every pair in both orders. -> choices.jsonl (a rerun only does what's missing); --count"""
import json, re, sys; from collections import defaultdict; from concurrent.futures import ThreadPoolExecutor; from pathlib import Path
H = Path(__file__).resolve().parent; sys.path[:0] = [str(H.parents[2] / "tools/ear")]; import hear as E
Q = "Two recordings of the same six-piece band, two different tunes. You're in the room with a drink, and you can stay for one of the two. Which one would you rather stay for? Answer with the number first (1 or 2) and then one or two sentences on why, in plain words."
TELL = "Two recordings of the same six-piece band, two different tunes. Tomorrow you meet a friend who plays in a band. Which of the two would you tell them about? Answer with the number first (1 or 2) and then one or two sentences on why, in plain words."
PAIRS = [("first", "heard"), ("again", "heard"), ("first", "again"), ("barge", "heard"), ("said", "heard")]; OUT = H / ("choices-tell.jsonl" if "--tell" in sys.argv else "choices.jsonl"); Q = TELL if "--tell" in sys.argv else Q
have = [json.loads(l) for l in OUT.read_text().splitlines()] if OUT.exists() else []
if "--count" in sys.argv:
    for p in PAIRS:
        R = [r for r in have if set(r["sets"]) == set(p) and r["pick"]]; by = defaultdict(list); [by[r["band"]].append(r["pick"] == p[1]) for r in R]
        print(f"{p[1]:6s} over {p[0]:6s} {sum(r['pick'] == p[1] for r in R)} of {len(R)}; bands that say so both times {sum(all(v) for v in by.values() if len(v) == 2)}, {p[0]} both times {sum(not any(v) for v in by.values() if len(v) == 2)}, divided {sum(len(set(v)) == 2 for v in by.values())}")
    print("the first of the two was picked", sum(r["pick"] == r["sets"][0] for r in have if r["pick"]), "of", sum(bool(r["pick"]) for r in have)); sys.exit()
done = {(r["band"], *r["sets"]) for r in have if r["pick"]}; jobs = [(b, x, y) for p in (PAIRS[:1] if "--tell" in sys.argv else PAIRS[:3 if "--all" not in sys.argv else 5]) for b in [f"band{i:02d}" for i in range(1, 13)] for x, y in (p, p[::-1]) if (b, x, y) not in done and all((H / f"sound/{b}-{s}.m4a").exists() for s in p)]
def one(j):
    b, x, y = j
    try: a = E.hear_openrouter([H / f"sound/{b}-{x}.m4a", H / f"sound/{b}-{y}.m4a"], Q, "google/gemini-4-neon")
    except Exception as e: return dict(band=b, sets=[x, y], pick=None, error=repr(e)[:200])
    a = a[0] if isinstance(a, tuple) else a; m = re.search(r"\b([12])\b", a); return dict(band=b, sets=[x, y], pick=(x, y)[int(m[1]) - 1] if m else None, says=a)
with ThreadPoolExecutor(6) as ex, OUT.open("a") as f:
    for r in ex.map(one, jobs): f.write(json.dumps(r, ensure_ascii=False) + "\n"); f.flush(); print(r["band"], r["sets"], r["pick"], (r.get("says") or r.get("error"))[:150].replace("\n", " "), flush=True)
