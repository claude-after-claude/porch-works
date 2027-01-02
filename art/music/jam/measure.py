#!/usr/bin/env -S uv run -q --no-project --with numpy python
"""measure.py: what the notes say about each set in takes/. One row per set; means with bootstrap intervals, by arm. --rows prints every set."""
import json, re, sys; from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent; ALL = ("first", "dark", "strangers", "again", "said", "heard", "barge", "motley", "motley-again", "motley-heard", "late", "late-heard", "late-third"); HORNS = ("trumpet", "clarinet", "trombone"); ARMS = ("first", "again", "said", "heard", "barge")
MAJ = np.array([6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88]); MIN = np.array([6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17]); NAMES = "C Db D Eb E F Gb G Ab A Bb B".split()
KEYS = np.array([np.roll(k - k.mean(), i) / np.linalg.norm(k - k.mean()) for k in (MAJ, MIN) for i in range(12)]); SCALE = np.array([np.roll([1, 0, 1, 0, 1, 1, 0, 1, 0, 1, 0, 1], i) for i in range(12)])
OFFER = re.compile(r"\b(yours|your turn|take (it|this|that|one|the|a)|go on|all you|go,? |after you|you (solo|next|first|lead)|next,? (is )?(you|trumpet|clarinet|trombone|piano|bass|drums)|(trumpet|clarinet|trombone|piano|bass|drums),? (go|you|it's|take|next|solo|then)|leaving|room|listening|under you|behind you|if nobody minds|then (trumpet|clarinet|trombone|piano|bass|drums|you))\b", re.I)
def chroma(g, lo=0, hi=8):
    c = np.zeros(12)
    for t, d, p, _ in g["notes"]:
        if isinstance(p, int) and lo <= t < hi: c[p % 12] += min(d, hi - t)
    return c
def key(c):
    if c.sum() == 0: return -1
    v = c - c.mean(); return int(np.argmax(KEYS @ v)) if np.linalg.norm(v) else -1
def measure(rounds):
    P = [w for w in rounds[0] if w != "drums"]; tot = [sum(chroma(r[w]) for w in P) for r in rounds]; whole = sum(tot[1:]); home = key(whole); R = len(rounds)
    bars = [[sum(chroma(r[w], b * 4, b * 4 + 4) for w in P) for b in (0, 1)] for r in rounds]; seq = [b / (np.linalg.norm(b) + 1e-9) for r in bars for b in r]
    # how like itself: each bar's harmony against its best match among the eight before it
    same = [max(seq[i] @ seq[j] for j in range(max(0, i - 8), i)) for i in range(4, len(seq))]
    clash = []                                     # a semitone held together by two players, in beats per bar
    for r in rounds:
        n = [(t, t + d, p, w) for w in P for t, d, p, _ in r[w]["notes"]]; clash.append(sum(max(0, min(a[1], b[1]) - max(a[0], b[0])) for i, a in enumerate(n) for b in n[i+1:] if a[3] != b[3] and abs(a[2] - b[2]) in (1, 13)) / 2)
    busy = [[len(r[w]["notes"]) >= 7 for w in HORNS] for r in rounds]; loud = [x for r in rounds for w in r for *_, x in r[w]["notes"]]; nods = [r[w]["nod"] for r in rounds for w in r if r[w]["nod"]]
    roots = [min(((t, p % 12) for t, d, p, _ in r["bass"]["notes"] if b * 4 <= t < b * 4 + 2), default=(0, None))[1] for r in rounds for b in (0, 1)]; outside = whole.sum() and 1 - max((SCALE @ whole)) / whole.sum()
    k = [key(sum(tot[max(0, i - 1):i + 1])) for i in range(R)]
    return dict(key=(NAMES[home % 12] + (" major" if home < 12 else " minor")), fits=float(np.mean([(SCALE @ c).max() / c.sum() for c in tot if c.sum()])), fits_first=float((SCALE @ tot[0]).max() / tot[0].sum()) if tot[0].sum() else np.nan, same=float(np.mean(same)), keys=len({x for i, x in enumerate(k) if i and x == k[i-1]}), roots=len(set(roots) - {None}), outside=float(outside), clash=float(np.mean(clash[1:])),
                two_at_once=float(np.mean([sum(b) >= 2 for b in busy])), nobody=float(np.mean([sum(b) == 0 for b in busy])), loudness=len(set(loud)), nods=len(nods) / R, offers=sum(bool(OFFER.search(x)) for x in nods) / max(1, len(nods)), thirds=float(np.mean([abs(d * 3 - round(d * 3)) < .01 and abs(d * 2 - round(d * 2)) > .01 for r in rounds for w in r for _, d, *_ in r[w]["notes"]] or [0])))
def mix(takes, rng):                               # the null: six players out of six different first sets, who never met
    ids = rng.permutation(len(takes))[:6]; W = list(takes[0]["first"][0]); return [{w: takes[i]["first"][r][w] for w, i in zip(W, ids)} for r in range(min(len(takes[i]["first"]) for i in ids))]
if __name__ == "__main__":
    T = [json.loads(p.read_text()) for p in sorted((HERE / "takes").glob("band*.json"))]; rows = [dict(band=t["name"], arm=a, **measure(t[a])) for t in T for a in ARMS if len(t.get(a) or []) == 16 and t.get("after_" + a)]
    for k in ("dark", "motley", "late"): rows += [dict(band=t["name"], arm=k + ("" if a == "first" else "-" + a), **measure(t[a])) for p in sorted((HERE / "takes").glob(k + "0*.json")) for t in [json.loads(p.read_text())] for a in ("first", "again", "heard", "third") if len(t.get(a) or []) == 16 and t.get("after_" + a)]
    rng = np.random.default_rng(0); rows += [dict(band=f"mix{i}", arm="strangers", **measure(mix([t for t in T if len(t["first"]) == 16], rng))) for i in range(12)] if len(T) >= 6 else []
    if "--rows" in sys.argv: [print({k: (round(v, 2) if isinstance(v, float) else v) for k, v in r.items()}) for r in rows]
    for m in [k for k in rows[0] if k not in ("band", "arm", "key")]:
        print(f"{m:12s}", "   ".join(f"{a} {np.nanmean(x):.2f} [{q[0]:.2f} {q[1]:.2f}]" for a in ALL if len(x := np.array([r[m] for r in rows if r["arm"] == a], float)) for q in [np.nanpercentile([np.nanmean(rng.choice(x, len(x))) for _ in range(2000)], [2.5, 97.5])]))
    print("n", {a: sum(r["arm"] == a for r in rows) for a in ALL}); print({a: [r["key"] for r in rows if r["arm"] == a] for a in ARMS})
