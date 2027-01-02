"""Cassis, 29 December. Three photographs Clément took from a boat, read from left to right. Nothing in the tune is mine: 55 pixels of rock are a step of the scale.
  one    the skyline of the first cliff: a cello. The white line of a plane, top left: a flute, for exactly as long as the line is. The pines on the edge: a harp, up there
  two    the sun on the sea, from the horizon to the boat: every pluck is a glint that is in the picture, as far left or right of the sun's path as it is there
  three  the second cliff, and the same line upside down in the water, played by a horn, an eighth late, because water is"""
import os; os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")      # eight cores getting in each other's way are ten times slower than one
import sys, json
from pathlib import Path
import numpy as np, soundfile as sf
M = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(M)]
import instruments as I, iowa
from instruments import SR, hz
src = (M / "lily-pads/harps.py").read_text(); rng = np.random.default_rng(29)
def filt(x, lo=None, hi=None): return I.filt(x, lo, hi) if x.ndim == 1 else np.stack([I.filt(x[:, c], lo, hi) for c in (0, 1)], 1)
exec(src[src.index("def pluck"):src.index("STEP =")])
src = Path.home().joinpath("projects/radio-lagon/player.py").read_text(); exec(src[src.index("def sea("):src.index('return (np.tanh(x * .22) * .6).astype("f4")')] + 'return (np.tanh(x * .22) * .6).astype("f4")')
E = json.load(open(Path(__file__).with_name("edge.json"))); LYD = [0, 2, 4, 6, 7, 9, 11]; E8 = .43
def note(deg, root=43): return root + 12 * (deg // 7) + LYD[deg % 7]                      # G lydian: G major with the fourth raised, which is what bright limestone sounds like
def line(y, cells, foot):                                                                # -> [(start, length, degree)] in eighths; a small bump in the rock doesn't change the note
    y = np.array(y, float); x = np.linspace(0, len(y), cells + 1).astype(int); h = [(foot - np.median(y[a:b])) / 55 for a, b in zip(x, x[1:])]; d = [round(h[0])]
    for q in h[1:]: d.append(d[-1] if abs(q - d[-1]) < .62 else round(q))
    out = []
    for i, k in enumerate(d):
        if out and out[-1][2] == k and out[-1][1] < 9: out[-1][1] += 1
        else: out.append([i, 1, k])
    return out
N = int(108 * SR); dry = np.zeros((N, 2)); far = np.zeros((N, 2)); score = []
def put(x, t, pan, g=1., bus=dry, who=""):
    i = int(t * SR); x = x[:N - i]; a = (pan + 1) * np.pi / 4; bus[i:i+len(x), 0] += x * g * np.cos(a); bus[i:i+len(x), 1] += x * g * np.sin(a)
def when(t0, e, cells): return t0 + E8 * (e + .5 * np.sin(np.pi * e / cells) + (max(0, e - cells + 8) ** 2) * .03)             # it leans in, and slows where the rock leaves the picture
def cello(L, t0, cells, root, lo, hi):                                                    # a step that follows at once is under the same bow
    i = 0
    while i < len(L):
        j = i + 1
        while j < len(L) and j - i < 3 and abs(L[j][2] - L[j-1][2]) <= 2 and L[j-1][1] <= 4: j += 1
        g = L[i:j]; t = [when(t0, q[0], cells) for q in g] + [when(t0, g[-1][0] + g[-1][1], cells)]; v = lo + (hi - lo) * (g[0][2] / max(q[2] for q in L)) + rng.uniform(-.04, .04)
        put(I.cello(tuple(note(q[2], root) for q in g), tuple(b - a for a, b in zip(t, t[1:])), float(np.clip(v, .2, .9)), ring=.35 if j < len(L) else 2.2), t[0] + abs(rng.normal(0, .02)), -.12, .62); score.extend((round(t[k], 2), "cello", note(q[2], root)) for k, q in enumerate(g)); i = j
CH = [(43, 0, (0, 2, 4, 6)), (45, 1, (1, 3, 5, 0)), (40, 5, (5, 0, 2, 4)), (42, 6, (6, 1, 4, 2)), (47, 2, (2, 4, 6, 1)), (50, 4, (4, 6, 1, 0))]       # G, A over it, Em, D/F#, Bm, D
def harp(L, t0, cells, loud):                                                             # a chord under every place where the line has settled, and it's never the same chord twice running
    last = None; free = 0
    for e, n, d in L:
        if n < 2 or e < free: continue
        c = min((c for c in CH if c is not last), key=lambda c: (d % 7 not in c[2]) * 3 + rng.random()); last = c; free = e + 4 + rng.integers(0, 3); t = when(t0, e, cells)
        tones = [c[0]] + [min((note(k) for k in range(5, 17) if k % 7 == q), key=lambda m: abs(m - at)) for q, at in zip(c[2][1:], (59, 64, 69))]
        for k, m in enumerate(sorted(tones)): put(pluck(m, loud * rng.uniform(.8, 1.1), .35, 3.6), t + .075 * k + rng.uniform(0, .02), .1 + .13 * k, .55)
# one ------------------------------------------------------------------------------------------------------------------------------------------------------------
t1, c1 = 3.0, 76; one = line(E["one"], c1, 985); cello(one, t1, c1, 43, .34, .80); harp(one, t1, c1, .34)
a, b = when(t1, 133 / 1659 * c1, c1), when(t1, 305 / 1659 * c1, c1); x = iowa.play("flute", 90, b - a + .8, .30); k = np.linspace(0, 1, len(x)); put(x * np.sin(np.pi * k ** .8) ** .7, a, -.75, .30, far)      # the plane
rough = np.array(E["one"], float); rough = np.abs(rough - np.convolve(np.pad(rough, 30, "edge"), np.ones(61) / 61, "valid")); trees = []
for x in np.argsort(-rough[:1450]):
    if len(trees) < 9 and all(abs(x - q) > 55 for q in trees): trees.append(int(x))
for x in trees: put(pluck(note(int(rng.choice([14, 15, 16, 18, 19]))), rng.uniform(.25, .42), .6, 1.6), when(t1, x / 1659 * c1, c1), -.7 + 1.4 * x / 1659, .45, far)
# two ------------------------------------------------------------------------------------------------------------------------------------------------------------
t2 = when(t1, c1, c1) + 2.0; G = np.array(E["glitter"], float); G[:, 1] += 1030; top, bot, mid, D = 1136., 1330., 832., 25.; G = G[(G[:, 1] > top) & (G[:, 1] < bot) & (G[:, 2] > 238)]
f = (G[:, 1] - top) / (bot - top); wide = 60 + 330 * f; G = G[abs(G[:, 0] - mid) < wide]; f = (G[:, 1] - top) / (bot - top); want = 210
p = (.35 + f) * np.exp(-((G[:, 0] - mid) / (120 + 260 * f)) ** 2); pick = np.sort(rng.choice(len(G), min(want, len(G)), replace=False, p=p / p.sum())); t = np.sort(f[pick] ** .75) * D
for q, tt in zip(pick[np.argsort(f[pick])], t):
    side = (G[q, 0] - mid) / 390; d = 14 + 4 + int(round(side * 13)); s = np.sin(np.pi * min(1, tt / D + .06)) ** .6; put(pluck(note(d), float(rng.uniform(.18, .5) * (.45 + .75 * s)), .7, 2.2), t2 + tt + rng.uniform(0, .05), float(np.clip(side * 1.1, -.9, .9)), .42); score.append((round(t2 + tt, 2), "glint", note(d)))
for m, at, d, v in ((55, 0, 9.5, .30), (50, 9, 8.5, .34), (43, 17, 9.5, .30)): x = iowa.play("horn", m, d, v); k = np.linspace(0, 1, len(x)); put(x * np.minimum(1, np.minimum(k * 5, (1 - k) * 3.5)) ** 1.3, t2 + at, .15, .55, far)      # the horizon
# three ----------------------------------------------------------------------------------------------------------------------------------------------------------
t3, c3 = t2 + D + 1.2, 66; three = line(E["two"], c3, 559); cello(three, t3, c3, 55, .36, .78); harp(three, t3, c3, .30)
for e, n, d in three:
    x = iowa.play("horn", note(-d, 55), when(t3, e + n, c3) - when(t3, e, c3) + .25, .34); put(x, when(t3, e + 1, c3), .45, .50, far); score.append((round(when(t3, e + 1, c3), 2), "horn", note(-d, 55)))
end = when(t3, c3, c3) + .9
for k, m in enumerate((31, 43, 50, 57, 59, 66, 71, 78)): put(pluck(m, .42 - .02 * k, .4, 6.), end + .13 * k, -.3 + .1 * k, .6)
total = int((end + 9.5) * SR); assert total < N, total / SR
ir = np.random.default_rng(1).normal(size=(int(2.8 * SR), 2)) * np.exp(-np.arange(int(2.8 * SR)) / SR * 2.6)[:, None]; ir[:int(.09 * SR)] = 0; ir = filt(ir, 250, 3200); ir /= np.sqrt((ir ** 2).sum(0))      # a cliff gives it back, late
from scipy.signal import oaconvolve
wet = np.stack([oaconvolve((dry * .16 + far * .5)[:, c], ir[:, c])[:N] for c in (0, 1)], 1); mix = (dry + far * .8 + wet)[:total]; mix /= abs(mix).max()
s = sea(1229, 112).astype(float)[4 * SR:4 * SR + total]; tt = np.arange(total) / SR; mix = np.tanh((mix * 1.15 + s * .30 * np.interp(tt, [0, 3, 6, end, end + 4, total / SR], [1, .9, .55, .55, 1, 1])[:, None])) * .86
mix *= np.minimum(1, np.minimum(tt / 1.5, (total / SR - tt) / 4.5))[:, None]; sf.write("cassis.wav", mix, SR, subtype="PCM_16"); json.dump(sorted(score), open("score.json", "w"))
print(f"{total/SR:.1f} s; cliff one {t1:.1f}, sun {t2:.1f}, cliff two {t3:.1f}, end {end:.1f}; {len(one)}+{len(three)} notes of rock, {len(pick)} glints, plane {a:.1f} to {b:.1f}")
nm = lambda m: "C C# D D# E F F# G G# A A# B".split()[m % 12] + str(m // 12 - 1); print("one:", " ".join(f"{nm(note(d))}:{n}" for _, n, d in one)); print("two:", " ".join(f"{nm(note(d, 55))}:{n}" for _, n, d in three))
