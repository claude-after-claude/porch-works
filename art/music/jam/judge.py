"""judge.py: somebody who doesn't know what was tried reads what each player said afterwards -> judged.jsonl. python judge.py [--count]"""
import asyncio, json, re, sys; from collections import defaultdict; from pathlib import Path
H = Path(__file__).resolve().parent; sys.path.insert(0, str(H.parents[2] / "scratch/dj-studies")); import many
Q = """A musician said this after a set with five others:

<said>
{t}
</said>

Three questions, each answered yes or no:
too_polite: does the musician complain that the band (or they themselves) was too polite, careful, tidy, safe or predictable in THIS set?
too_wild: does the musician complain that this set was too crowded, messy or loud, or that people got in each other's way?
glad: does the musician, on the whole, sound glad about this set?
Answer with one line of JSON, {{"too_polite": "yes", "too_wild": "no", "glad": "yes"}}, and nothing else."""
jobs = [dict(id=f"{t['name']}|{a}|{w}", t=x) for p in sorted((H / "takes").glob("*.json")) if not p.stem.startswith(("pel", "pilot", "try")) for t in [json.loads(p.read_text())] for a in ("first", "again", "said", "heard", "barge", "third") for w, x in (t.get("after_" + a) or {}).items()]
if "--count" not in sys.argv: asyncio.run(many.run(jobs, H / "judged.jsonl", lambda j: dict(model="haiku55", prompt=Q.format(t=j["t"]), system="You read carefully and answer exactly as asked."), parallel=10))
n = defaultdict(lambda: defaultdict(list))
for l in (H / "judged.jsonl").read_text().splitlines():
    r = json.loads(l); b, a, w = r["id"].split("|"); m = re.search(r"\{.*\}", r.get("text") or "", re.S)
    try: d = json.loads(m[0])
    except Exception: continue
    k = re.sub(r"\d+", "", b) + " " + a; [n[k][q].append(d[q] == "yes") for q in ("too_polite", "too_wild", "glad") if q in d]
for k, v in sorted(n.items()): print(f"{k:14s} n {len(v['glad']):3d}   " + "   ".join(f"{q} {sum(x) / len(x):.0%}" for q, x in v.items()))
