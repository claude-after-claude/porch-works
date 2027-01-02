#!/usr/bin/env -S uv run -q --no-project --with numpy --with scipy --with soundfile python
"""choir.py: "From Inside It's All Doors". One chord, a minute and ten, fifty voices, real long notes from VocalSet (CC BY 4.0). Nobody ever sings longer in one go than that person really held that note.
Writes pews.wav (the whole, from the pews), inside.wav (from one of the places in it; the same moment) and doors.json (who breathes when)."""
import json, sys; from pathlib import Path
import numpy as np, soundfile as sf; from scipy.signal import butter, sosfilt, fftconvolve
H = Path(__file__).resolve().parent; V = Path("/var/tmp/dj-choir/v"); SR = 44100; T0 = 3.2; LONG = 70.; END = T0 + LONG; N = int((END + 7) * SR); R = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 37)
NOTES = json.loads((H / "steady.json").read_text()); rms = lambda x: np.sqrt((x ** 2).mean() + 1e-15)
# the parts: (note to sing, the note they really sang, women or men, how many). C major, because that's nearly what they sang: nobody is moved by more than two semitones
PARTS = [("soprano", 76, 77, "f", 9), ("second soprano", 72, 72, "f", 9), ("alto", 60, 60, "f", 6), ("high tenor", 67, 65, "m", 6), ("tenor", 64, 65, "m", 8), ("baritone", 60, 60, "m", 5), ("bass", 48, 48, "m", 7)]
ROWS = 5; PER = 10; YOU = 27                                                                # five rows of ten; you are number 27: third row, a bit to the right of the middle
def pool(sung, sex):
    """{singer: {vowel: [held notes on that pitch]}}"""
    d = {}
    for q in NOTES:
        if q[0][0] != sex or abs(q[3] - sung) > 1.45 or (sex == "f" and "forte" in q[0] and sung > 70): continue
        d.setdefault(q[0].split("_")[0], []).append(q)
    return d
seats = []
for part, note, sung, sex, many in PARTS:
    p = pool(sung, sex); who = sorted(p, key=lambda w: (-sum(q[2] - q[1] for q in p[w]), w)); assert who, part; print(f"{part}: {many} voices by {min(many, len(who))} people")
    for i in range(many): seats.append(dict(part=part, note=note, singer=who[i % len(who)], takes=p[who[i % len(who)]], turn=i // len(who)))
# where they stand: the low ones at the back, like with like, as choirs do
order = [s for name in ("soprano", "second soprano", "alto", "high tenor", "tenor", "baritone", "bass") for s in seats if s["part"] == name]; assert len(order) == 50
# within a part: nobody beside themselves, and nobody who breathes often beside somebody who does too; seat 27 keeps its voice
often = lambda s: LONG / max(3., np.median([q[6] for q in s["takes"]])); place = lambda i: (i // PER, i % PER if (i // PER) % 2 == 0 else PER - 1 - i % PER)
crowd = lambda o: sum((often(a) * often(b)) ** 2 + (1e6 if a["singer"] == b["singer"] else 0) for i, (a, b) in enumerate(zip(o, o[1:])) if i // PER == (i + 1) // PER)
index = {place(i): i for i in range(50)}; mine_ = index[(YOU // PER, YOU % PER)]
for _ in range(6000):
    i, j = (int(x) for x in R.integers(50, size=2))
    if i != j and mine_ not in (i, j) and order[i]["part"] == order[j]["part"]:
        o = list(order); o[i], o[j] = o[j], o[i]
        if crowd(o) <= crowd(order): order = o
for i, s in enumerate(order): s["row"], s["col"] = i // PER, i % PER if (i // PER) % 2 == 0 else PER - 1 - i % PER
at = {(s["row"], s["col"]): s for s in order}; you = at[(YOU // PER, YOU % PER)]

def level(y, even):                                                                                # its own swelling evened out
    h = int(.15 * SR); c = np.cumsum(np.r_[np.zeros(h), y ** 2, np.zeros(h)]); e = np.sqrt((c[2 * h:] - c[:-2 * h])[:len(y)] / (2 * h) + 1e-12); y = y * (np.median(e) / np.maximum(e, .12 * np.median(e))) ** even; return y / rms(y)
raw = {}; drift = []
def held_up(x, sr, have, note):
    """In a choir the others hold you up; these people sang alone and sank or climbed a little on a long breath. Follows the slow wandering of the pitch and takes nine tenths of it away; the trembling of the voice stays."""
    f0 = 440 * 2 ** ((have - 69) / 12); w = int(.12 * sr); h = int(.06 * sr); lo, hi = int(sr / f0 / 2 ** (1.6 / 12)), int(sr / f0 * 2 ** (1.6 / 12)) + 2; at = []; cents = []
    for i in range(0, len(x) - w - hi, h):
        a = x[i:i + w]; c = np.array([a @ x[i + k:i + k + w] / (np.sqrt((a @ a) * (x[i + k:i + k + w] @ x[i + k:i + k + w])) + 1e-12) for k in range(lo, hi + 1)]); j = int(np.argmax(c))
        if 0 < j < len(c) - 1 and c[j] > .6: y0, y1, y2 = c[j - 1:j + 2]; at.append(i + w / 2); cents.append(12 * np.log2(sr / (lo + j + .5 * (y0 - y2) / (y0 - 2 * y1 + y2 - 1e-12)) / f0))
    if len(at) < 6: return 2 ** ((note - have) / 12) * np.ones(len(x))
    k = np.hanning(13); k /= k.sum(); q = np.pad(np.array(cents), 6, mode="edge"); slow = np.convolve(q, k, "valid"); drift.append(float(np.ptp(slow))); return 2 ** ((note - have - .9 * np.interp(np.arange(len(x)), at, slow)) / 12)
def stretch(q, note, even):
    """one held note, really sung, tuned to `note`"""
    k = (q[0], q[1], note, even)
    if k not in raw: x, sr = sf.read(V / f"{q[0]}.wav"); x = x.mean(1) if x.ndim > 1 else x; x = x[int(q[1] * sr):int(q[2] * sr)]; pace = held_up(x, sr, q[3], note); go = np.cumsum(pace * sr / SR * 1.0); go = np.interp(np.arange(0, len(x) * SR / sr / pace.mean()), np.r_[0, np.cumsum(1 / pace) * SR / sr], np.arange(len(x) + 1)); raw[k] = level(np.interp(go, np.arange(len(x)), x), even)
    return raw[k]
def phrase(s, q, seconds, r, even):
    """`seconds` of this person on this note: the held note q, and where that isn't enough, other stretches of the same person on the same note, sung into one another"""
    y = stretch(q, s["note"], even); more = [z for z in s["takes"] if z[0][-1] == q[0][-1]] or [q]; i = int(r.integers(len(more))); x = int(.4 * SR)
    while len(y) < seconds * SR:
        i += 1; z = stretch(more[i % len(more)], s["note"], even); a = int(r.uniform(0, .25) * len(z)); z = z[a:]; w = np.linspace(0, np.pi / 2, x); y = np.r_[y[:-x], y[-x:] * np.cos(w) + z[:x] * np.sin(w), z[x:]]
    return y[:int(seconds * SR)]
# who breathes when: as long as the note was really held, never together with the one to the left or right, and never many at once
beside = lambda s, t: s["row"] == t["row"] and abs(s["col"] - t["col"]) == 1
grid = np.arange(T0, END, .05); mask = lambda g: sum(((grid >= a - .12) & (grid < b + .12)).astype(int) for a, b in g) if g else np.zeros(len(grid), int)
def draw(s):
    """one way this voice could get through the minute and ten: [(from, to, recording)], [(gone, back)]"""
    k = int(R.integers(9)); K = lambda i: s["takes"][(k + i) % len(s["takes"])]; held = lambda q: max(q[6], 3.); stop = END - held(K(0)) * R.uniform(.55, .98); use = []; gap = []
    while sum(held(n) for n in use) + sum(gap) < stop - T0: use.append(K(len(use) + 1)); gap.append(R.uniform(.55, .95))
    long = None
    if s is you: long = int(R.integers(2, max(3, len(use)))) if len(use) > 2 else 1; gap[long] = 2.05      # once, somewhere past the middle, for longer than it needs to be
    f = (stop - T0 - sum(gap)) / sum(held(n) for n in use)
    if not .5 < f <= 1: return None
    t = T0; P = []; G = []
    for n, g in zip(use, gap): P.append((t, t + f * held(n), n)); t += f * held(n); G.append((t, t + g)); t += g
    P.append((t, END, K(0)))
    return (P, G) if long is None or 42 < G[long][0] - T0 < 52 else None
ways = {id(s): [] for s in order}
for s in order:
    for go in range(4000):
        w = draw(s)
        if w: ways[id(s)].append((w, mask(w[1])))
        if len(ways[id(s)]) >= (420 if s is not you else 60): break
    assert ways[id(s)], s
now = {id(s): ways[id(s)][0] for s in order}
for sweep in range(14):
    for s in order:
        rest = sum(now[id(t)][1] for t in order if t is not s); side = sum(now[id(t)][1] for t in order if beside(s, t)); mine = sum(now[id(t)][1] for t in order if t is not s and t["part"] == s["part"]); cost = lambda m: 30 * (m * side).sum() + 4 * (m * np.maximum(0, mine - 1) ** 2).sum() + (m * np.maximum(0, rest - 5) ** 2).sum() + 2 * (m * (rest == 0)).sum() * -1
        now[id(s)] = min(ways[id(s)], key=lambda w: cost(w[1]))
# then everybody may shift one breath at a time a little, as long as nobody has to sing for longer than they can, until no two neighbours are gone together
cur = {k: ([list(x) for x in w[0][0]], [list(x) for x in w[0][1]], w[1].copy()) for k, w in now.items()}; total = sum(c[2] for c in cur.values()); by = {id(s): s for s in order}
def quick(g):
    m = np.zeros(len(grid), int)
    for a, b in g: m[max(0, int(np.ceil((a - .12 - T0) / .05))):max(0, int(np.ceil((b + .12 - T0) / .05)))] += 1
    return m
pain = lambda m, rest, side, mine: 60 * (m * side).sum() + (m * np.maximum(0, rest - 5) ** 2).sum() + 3 * (m * np.maximum(0, mine - 1) ** 2).sum()
near = {id(s): [id(t) for t in order if beside(s, t)] for s in order}; same = {id(s): [id(t) for t in order if t is not s and t["part"] == s["part"]] for s in order}; can = lambda q: max(q[6], 3.)
clash = lambda k: sum((cur[k][2] * cur[t][2]).sum() for t in near[k]); GO = 420000; bad = []
for go in range(GO):
    if go % 200 == 0: bad = [k for k in cur if clash(k)]
    if not bad and go > GO * .6: break
    k = bad[int(R.integers(len(bad)))] if bad and R.random() < .6 else id(order[int(R.integers(50))]); P, G, m = cur[k]
    if R.random() < .12: w = ways[k][int(R.integers(len(ways[k])))]; newP, newG = [list(x) for x in w[0][0]], [list(x) for x in w[0][1]]
    elif G:                                                                                   # one breath, or several in a row, a little earlier or later
        i = int(R.integers(len(G))); e = i if R.random() < .5 else int(R.integers(i, len(G))); by_ = R.normal(0, .5); newG = [list(x) for x in G]; newP = [list(x) for x in P]
        for h in range(i, e + 1): newG[h] = [G[h][0] + by_, G[h][1] + by_]
        if k in bad and go > GO * .3 and R.random() < .4 and newG[i][1] - newG[i][0] < 1.5: newG[i][1] = newG[i][0] + R.uniform(.42, .95)
        for h in range(i, e + 1): newP[h][1] = newG[h][0]; newP[h + 1][0] = newG[h][1]
        if any(not 1.3 <= newP[h][1] - newP[h][0] <= can(newP[h][2]) for h in (i, e + 1)) or any(b - a > 1.5 and not 42 < a - T0 < 52 for a, b in newG): continue
    else: continue
    mm = quick(newG); rest = total - m; side = sum(cur[t][2] for t in near[k]); mine = sum(cur[t][2] for t in same[k]); heavy = 1 if go < GO * .6 else 12; worse = pain(mm, rest, side * heavy, mine) - pain(m, rest, side * heavy, mine)
    if worse <= 0 or R.random() < np.exp(-worse / (40 * max(0, 1 - go / GO / .6) ** 2 + 3)): cur[k] = (newP, newG, mm); total = rest + mm
plan = {k: [tuple(x) for x in c[0]] for k, c in cur.items()}; gaps = {k: [tuple(x) for x in c[1]] for k, c in cur.items()}
print('planned after', go, 'tries; still clashing:', len(bad), flush=True)
# the sound
swell = lambda t: np.interp(t, [T0, T0 + 6, T0 + 30, T0 + 44, T0 + 58, END], [.5, .6, 1., .95, .6, .34])
BREATHS = [("D4XX-567267", .14, 1.22), ("qooeego-536840", .96, 1.83), ("mooncubedesign-319247", 0., .4), ("batchku-10006", 0., .36), ("D4XX-567267", 6.12, 7.12), ("balloonhead-427365", 2.94, 3.18), ("Joma86-532864", 3.6, 5.6), ("ceoux-338197", .3, .58)]      # real people breathing in, CC0, freesound.org
IN = []
for name, a, b in BREATHS: x, sr = sf.read(V.parent / f"breath/{name}.wav"); assert sr == SR; x = sosfilt(butter(2, 180, "high", fs=SR, output="sos"), x[int(a * SR):int(b * SR)]); IN.append(x / rms(x))
def air(long, r, whose):                                                                     # a breath in: the end of a real one, as much of it as there's time for
    x = IN[whose % len(IN)]; f = r.uniform(.93, 1.07); x = np.interp(np.arange(0, len(x) - 1, f), np.arange(len(x)), x); n = min(len(x), int(long * SR)); z = x[-n:].copy(); k = int(.35 * n); z[:k] *= np.linspace(0, 1, k) ** 1.5; e = int(.03 * SR); z[-e:] *= np.linspace(1, 0, e); return z / rms(z)
pews = np.zeros((N, 2)); inside = np.zeros((N, 2)); send_p = np.zeros((N, 2)); send_i = np.zeros((N, 2))
def low(x, hz): return x if hz > 15000 else sosfilt(butter(2, hz, fs=SR, output="sos"), x)
def add(bus, y, a, side, g): L, r = np.sqrt((1 - side) / 2), np.sqrt((1 + side) / 2); a = int(a); y = y[:N - a]; bus[a:a + len(y), 0] += y * g * L; bus[a:a + len(y), 1] += y * g * r
LEVEL = dict(zip([p[0] for p in PARTS], (.5, .66, .8, .72, .85, .85, 1.25)))
def sung(s, even):
    r = np.random.default_rng(1000 + s["row"] * PER + s["col"]); track = np.zeros(N)
    for i, (a, b, n) in enumerate(plan[id(s)]):
        y = phrase(s, n, b - a, r, even).copy(); t = np.arange(len(y)) / SR; grow = r.uniform(1.1, 1.9)
        y *= np.clip(t / .35, 0, 1) ** .7 if i == 0 else (.16 + .84 * np.clip(t / grow, 0, 1) ** 1.3) * np.clip(t / .18, 0, 1); last = b >= END - .01; off = r.uniform(.9, 1.9) if last else r.uniform(.16, .3); y *= np.clip((len(y) / SR - t) / off, 0, 1); k = int(a * SR); track[k:k + len(y)] += (y * swell(a + t))[:N - k]
    return track
for s in order:
    dx, dy = (s["col"] - you["col"]) * .75, (s["row"] - you["row"]) * 1.; d = max(.55, np.hypot(dx, dy)); own = s is you; r = np.random.default_rng(5000 + s["row"] * PER + s["col"]); track = sung(s, .8); breath = np.zeros(N)
    for p, q in [(T0 - .95, T0 - .05)] + gaps[id(s)]:
        long = min(q - p, .62) * r.uniform(.8, 1); z = air(long, r, s["row"] * 7 + s["col"] * 3) * (.5 if p < T0 else 1); k = int((q - long - .03) * SR); breath[k:k + len(z)] += z[:N - k] * (.6 + .4 * swell(q))
    v = track * LEVEL[s["part"]] * .05; side = np.clip((s["col"] - 4.5) / 4.5, -1, 1) * .55; add(pews, low(v, 8000), 0, side, .5); add(send_p, v, 0, side, 1.)
    w = sung(s, .35) * LEVEL[s["part"]] * .05 if d < 1.6 else v                                # the ones beside you stay people
    if own: add(inside, w * .6 + low(w, 900) * .9, 0, 0., 3.5); add(inside, low(breath, 8500), 0, 0., .0085)
    else: g = 1.3 / d ** 2.7; side = np.clip(dx / (abs(dy) + .35) / 1.3, -1, 1) * .96; add(inside, low(w, 15500 if d < 1.3 else 9500 / max(1, d * .7)), 0, side, g * .95); add(inside, low(breath, 8500), 0, side, .0135 / d ** 1.6)
    add(send_i, v, 0, side * .5, .55)
def hall(x, secs, dark, before, seed):
    r = np.random.default_rng(seed); n = int(secs * 1.5 * SR); out = np.zeros_like(x); t = np.arange(n) / SR
    for c in (0, 1):
        z = r.normal(size=n) * 10 ** (-3 * t / secs); bright = low(z, dark); z = bright * np.exp(-t / secs * 1.2) + .5 * low(z, dark / 3); z[:int(before * SR)] = 0; z /= np.sqrt((z ** 2).sum()); out[:, c] = fftconvolve(x[:, c] * .7 + x[:, 1 - c] * .3, z)[:len(x)]
    return out
air_ = np.random.default_rng(9).normal(size=(N, 2)); air_ = np.stack([low(air_[:, c], 420) for c in (0, 1)], 1); air_ /= rms(air_); P = pews + hall(send_p, 3.2, 5200, .025, 1) * .55; I = inside + hall(send_i, 2.4, 4200, .02, 2) * .05
mid = slice(int((T0 + 20) * SR), int((T0 + 40) * SR)); P *= .11 / rms(P[mid]); I *= .11 / rms(I[mid]); P += air_ * .0011; I += air_ * .0011; top = max(abs(P).max(), abs(I).max()); print("peaks", round(abs(P).max(), 2), round(abs(I).max(), 2))
for name, x in (("pews", P), ("inside", I)): x = np.tanh(x * 1.05) / 1.05; x[:int(1.2 * SR)] *= np.linspace(0, 1, int(1.2 * SR))[:, None]; x[-int(1.5 * SR):] *= np.linspace(1, 0, int(1.5 * SR))[:, None]; assert np.isfinite(x).all(); sf.write(H / f"{name}.wav", x, SR)
D = [dict(part=s["part"], singer=s["singer"], row=s["row"], col=s["col"], you=s is you, sings=[[round(a, 2), round(b, 2), n[0]] for a, b, n in plan[id(s)]]) for s in order]; (H / "doors.json").write_text(json.dumps(dict(start=T0, end=END, length=round(N / SR, 2), voices=D)))
g = [(p, q) for s in order for p, q in gaps[id(s)]]; grid = np.arange(T0 + 2, END - 2, .05); out_now = np.array([sum(p <= t < q for p, q in g) for t in grid]); bad = sum(1 for s in order for t in order if beside(s, t) and id(s) < id(t) for p, q in gaps[id(s)] for a, b in gaps[id(t)] if p < b and a < q)
print('slow wandering taken out, semitones, median and most:', round(float(np.median(drift)), 2), round(max(drift), 2)); print(len(g), "doors;", "out at once: most", out_now.max(), "mean", round(out_now.mean(), 1), "; nobody missing in", f"{(out_now == 0).mean():.0%} of the time;", "neighbours gone together:", bad); print("your breaths:", [(round(p - T0, 1), round(q - p, 2)) for p, q in gaps[id(you)]], you["part"], you["singer"]); print(len({n[0] for s in order for _, _, n in plan[id(s)]}), "recordings of", len({s["singer"] for s in order}), "people")
