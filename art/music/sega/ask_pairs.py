#!/usr/bin/env python3
"""ask_pairs.py OUT.jsonl "question" A=pattern B=pattern ... : somebody with ears hears two recordings and picks; every pair of kinds, every seed, both orders. Patterns with {} for the seed. --count"""
import itertools, json, re, sys; from concurrent.futures import ThreadPoolExecutor; from pathlib import Path
H = Path(__file__).resolve().parent; sys.path[:0] = [str(H.parents[2] / "tools/ear")]; import hear as E
OUT = H / sys.argv[1]; Q = sys.argv[2]; K = dict(a.split("=", 1) for a in sys.argv[3:] if "=" in a); seeds = [s for s in range(1, 20) if all((H / p.format(s)).exists() for p in K.values())]
have = [json.loads(l) for l in OUT.read_text().splitlines()] if OUT.exists() else []; done = {(r["seed"], *r["pair"]) for r in have if r["pick"]}; jobs = [(s, a, b) for a, b in itertools.permutations(K, 2) for s in seeds if (s, a, b) not in done]
def one(j):
    s, a, b = j
    try: t = E.hear_openrouter([H / K[a].format(s), H / K[b].format(s)], Q, "google/gemini-4-neon")
    except Exception as e: return dict(seed=s, pair=[a, b], pick=None, error=repr(e)[:200])
    t = t[0] if isinstance(t, tuple) else t; m = re.search(r"\b([12])\b", t); return dict(seed=s, pair=[a, b], pick=(a, b)[int(m[1]) - 1] if m else None, says=t)
with ThreadPoolExecutor(4) as ex, OUT.open("a") as f:
    for r in ex.map(one, jobs): f.write(json.dumps(r, ensure_ascii=False) + "\n"); f.flush(); have.append(r)
for a, b in itertools.combinations(K, 2): R = [r for r in have if set(r["pair"]) == {a, b} and r["pick"]]; print(f"{a} {sum(r['pick'] == a for r in R)} : {sum(r['pick'] == b for r in R)} {b}")
R = [r for r in have if r["pick"]]; print("the first one picked", sum(r["pick"] == r["pair"][0] for r in R), "of", len(R))
