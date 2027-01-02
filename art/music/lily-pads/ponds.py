"""riv's pond: sixteen pads = the corners of a 4-cube, 64 one-way lanes, four schools that each visit every pad once and
together swim every lane once. All the ways to do it, and then: which one sounds best, and in what tuning?"""
import itertools, json
from pathlib import Path
import numpy as np
arc = {}
for a in range(16):
    for b in range(4): arc[a, a ^ (1 << b)] = len(arc)
loops = []
def go(p, seen):
    if len(p) == 16:
        if bin(p[-1]).count("1") == 1: loops.append(tuple(p))
        return
    for b in range(4):
        n = p[-1] ^ (1 << b)
        if not seen >> n & 1: go(p + [n], seen | 1 << n)
go([0], 1)
mask = [sum(1 << arc[l[i], l[(i + 1) % 16]] for i in range(16)) for l in loops]
by = [[i for i, m in enumerate(mask) if m >> a & 1] for a in range(64)]
ways = []
def cover(used, have):
    if len(have) == 4: ways.append(tuple(have)); return
    a = next(a for a in range(64) if not used >> a & 1)
    for i in by[a]:
        if not mask[i] & used: cover(used | mask[i], have + [i])
cover(0, [])
print(len(loops), "loops,", len(ways), "ways to share the pond")
assert (len(loops), len(ways)) == (2688, 3312), "not what riv and Selene counted"
if __name__ == "__main__":
    cost = {0: 6, 1: 5, 2: 1.2, 3: 0, 4: 0, 5: .3, 6: 2.2, 7: 0, 8: .1, 9: .1, 10: 1, 11: 2.5}
    L = np.array(loops); best = []
    for iv in itertools.product((2, 3, 4, 5), (3, 4, 5, 7), (7, 9, 10, 12), (12, 14, 16, 19)):
        if len(set(iv)) < 4: continue
        pad = np.array([sum(iv[b] for b in range(4) if p >> b & 1) for p in range(16)])
        if len(set(pad)) < 16 or len(set(pad % 12)) > 7: continue
        d = abs(pad[:, None] - pad[None]); C = np.array([[8 if x == 0 else cost[x % 12] + (3 if x in (1, 2) else 0) + (1.5 if x % 12 == 0 else 0) * 0 - (4.5 if x % 12 == 0 else 0) for x in r] for r in d])
        T = pad[L]                                                       # what each loop sings, from pad 0
        for w in ways:
            # everybody may start somewhere else on their own loop; school 1 starts at home
            S = [np.stack([np.roll(L[i], -k) for k in range(16)]) for i in w]
            P = {(x, y): np.array([[C[S[x][a], S[y][b]].sum() for b in range(16)] for a in range(16)]) for x, y in itertools.combinations(range(4), 2)} if False else None
            c = 0
            a = S[0][0]
            c1 = C[a, S[1]].sum(1); c2 = C[a, S[2]].sum(1); c3 = C[a, S[3]].sum(1)
            i1 = np.argsort(c1)[:3]; i2 = np.argsort(c2)[:3]; i3 = np.argsort(c3)[:3]
            for j in i1:
                for k in i2:
                    x = c1[j] + c2[k] + C[S[1][j], S[2][k]].sum()
                    if best and x > best[-1][0]: continue
                    for m in i3:
                        t = x + c3[m] + C[S[1][j], S[3][m]].sum() + C[S[2][k], S[3][m]].sum()
                        if len(best) < 12 or t < best[-1][0]:
                            best.append((float(t), iv, [S[0][0].tolist(), S[1][j].tolist(), S[2][k].tolist(), S[3][m].tolist()])); best.sort(key=lambda z: z[0]); best = best[:12]
    for b in best[:6]: print(round(b[0], 1), b[1])
    Path("best.json").write_text(json.dumps(best))
