"""All the ways to share the pond in which, in this tuning, the four schools only ever make the two chords. Then a chain of them, each
starting from the same four pads, so that every time round is a different one."""
import itertools, json
import numpy as np
from pathlib import Path
from ponds import loops, ways
iv = (2, 3, 12, 19); pad = [50 + sum(iv[b] for b in range(4) if p >> b & 1) for p in range(16)]
side = [p & 1 for p in range(16)]; pc = [x % 12 for x in pad]
good = []
for w in ways:
    R = [[loops[i][k:] + loops[i][:k] for k in range(16)] for i in w]
    a = R[0][0]
    ok = [[r for r in R[j] if all(side[r[t]] == side[a[t]] and pc[r[t]] != pc[a[t]] for t in range(16))] for j in (1, 2, 3)]
    for x, y, z in itertools.product(*ok):
        if all(len({pc[a[t]], pc[x[t]], pc[y[t]], pc[z[t]]}) == 4 for t in range(16)): good.append((a, x, y, z))
print(len(good), "ways to swim it on two chords only")
home = {}                                                                   # by the four pads everybody is on at some moment
for g in good:
    for t in range(16):
        r = [s[t:] + s[:t] for s in g]; key = frozenset(s[0] for s in r); pat = "".join("DE"[side[r[0][q]]] for q in range(16))
        home.setdefault((key, pat), []).append({s[0]: s for s in r})
k, v = max(home.items(), key=lambda q: (q[0][1].startswith("DDDDEEEE") or q[0][1].startswith("EEEEDDDD"), len(q[1])))
u = {json.dumps(sorted(x.values())): x for x in v}; print("most from one home:", sorted(pad[p] for p in k[0]), k[1], len(u))
print("patterns:", sorted({p for _, p in home})[:12])
Path("routes.json").write_text(json.dumps(dict(pad=pad, pattern=k[1], ways=[{str(a): b for a, b in x.items()} for x in u.values()])))
