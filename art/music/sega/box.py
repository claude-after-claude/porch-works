"""box.py: an accordion out of one real player's long tones (PhonosUPF, freesound.org, CC0; fetched by phonos.py). He swells and fades by 15 dB inside one tone; each note is looked up where his bellows were doing what this phrase wants: as loud, and going the same way. Two reeds a little apart, real button clicks, and a left hand."""
from people import *; import people; PH = Path("/var/tmp/sega/phonos")
RIGHT = [(59.05, "501982-accordion-expression", 16.25, 9.3), (60.06, "501982-accordion-expression", .75, 15.2), (62.03, "485880-accordion-tremolo-13", .4, 16.8), (62.03, "485881-accordion-crescendo-11", 18.8, 3.2), (64.0, "485882-accordion-tremolo-14", 1.1, 20.5), (68.21, "501996-accordion-sequence-7a", .02, .85), (72.02, "485626-accordion-6", .05, 3.4), (72.06, "502028-accordion-expression-2", .4, 13.5), (73.02, "485595-accordion-1", 10.33, 1.5), (74.99, "485615-accordion-4", .06, 11.6), (74.99, "485610-accordion-3", .12, 14.3), (77.15, "499506-accordion-sequence", 3.05, 2.1)]
def _cut(name, a, d): x, sr = sf.read(PH / f"{name}.mp3"); x = x.mean(1) if x.ndim > 1 else x; x = x[int(a * sr):int((a + d) * sr)]; return np.interp(np.arange(0, len(x) - 1, sr / SR), np.arange(len(x)), x) if sr != SR else x
HOP = 441
def _level(x): e = np.sqrt(np.add.reduceat(x ** 2, np.arange(0, len(x) - HOP, HOP)) / HOP); e = np.convolve(e, np.ones(7) / 7, "same"); return 20 * np.log10(e + 1e-7)
@lru_cache(None)
def reeds_():
    out = []
    for m, n, a, d in RIGHT: x = _cut(n, a, d); L = _level(x); top = np.percentile(L, 95); out.append((m, x * 10 ** (-top / 20), L - top))
    return out
@lru_cache(None)
def basses_():
    N = json.loads((PH / "notes.json").read_text()); out = []
    for k, v in N.items():
        for m, a, b, c, e in v:
            if 37 < m < 53 and c > .93 and b - a > .55: x = _cut(k, a, b - a); Y = abs(np.fft.rfft(x[:SR // 2] * np.hanning(len(x[:SR // 2])), 2 * SR)); f = 440 * 2 ** ((m - 69) / 12); H = [Y[int(2 * f * h * .98):int(2 * f * h * 1.02) + 2].max() for h in (1, 2, 3, 4)]; (out.append((m, x / rms(x), k)) if max(H[:2]) > .35 * max(H) else None)
    return out
@lru_cache(None)
def clicks():
    out = []
    for p in sorted(PH.glob("*accordion-buttons*.mp3")):
        x, sr = sf.read(p); x = x.mean(1) if x.ndim > 1 else x; h = sr // 200; e = np.sqrt(np.add.reduceat(x ** 2, np.arange(0, len(x) - h, h)) / h) + 1e-7; last = -99
        for i in range(8, len(e) - 20):
            if e[i] > 3.5 * np.median(e[i - 8:i]) and e[i:i + 3].max() > .15 * e.max() and i - last > 16: y = x[i * h - h // 2:i * h + int(.09 * sr)].copy(); y *= np.exp(-np.arange(len(y)) / sr / .03); out.append(y / (abs(y).max() + 1e-9)); last = i
    return out
def tone(m, d, want, slope, R, off=0.):
    """d seconds at pitch m, found where his bellows were at `want` dB under their loudest and moving by `slope` dB a second"""
    L = reeds_(); near = sorted(L, key=lambda q: abs(q[0] - m) + R.uniform(0, .9))[:2]; best = None
    for have, x, lev in near:
        r = 2 ** ((m + off - have) / 12); n = int((d + .05) * SR * r) + 4; k = n // HOP + 1
        if len(lev) <= k + 3: cand = [0]
        else: cand = R.integers(0, len(lev) - k - 2, 40)
        for i in cand:
            a, b = lev[min(i + 2, len(lev) - 1)], lev[min(i + k, len(lev) - 1)]; c = abs(.5 * (a + b) - want) + .25 * abs((b - a) / max(.15, d) - slope) + 1.2 * abs(have - m) + R.uniform(0, .8)
            if best is None or c < best[0]: best = (c, x, i * HOP, r, .5 * (a + b))
    _, x, i, r, got = best; n = int((d + .05) * SR); pos = i + np.arange(n) * r; span = len(x) - 2; pos = np.where(pos > span, span - (pos - span) % (.5 * span), pos); return np.interp(pos, np.arange(len(x)), x) * 10 ** (np.clip(want - got, -5, 4) / 20)
@as_("kord")
def box(B, bar, notes, loud=.8, gain=1., second=None, swell=None, brush=(), left=None, close=True):
    """left: chord names, one a bar: bass button on the beat, chord button after it"""
    R = B.R; st = [B.when(bar + int(p // 6), p % 6, "hands") for p, _, _ in notes]; L = len(notes); q0 = notes[-1][0] + notes[-1][1]; fin = B.when(bar + int(q0 // 6), q0 % 6, "hands"); span = fin - st[0]; st = [a - .012 * np.sin(np.pi * min(1, (a - st[0]) / span)) for a in st]
    peak = R.uniform(.45, .7); shape = swell or [.62, 1., .55]; db = lambda t: 20 * np.log10(max(.1, np.interp((t - st[0]) / span, [0, peak, 1], shape) * loud * B.push(bar))) * 1.3; slope = lambda t: (db(t + .15) - db(t - .15)) / .3; C = clicks()
    for i, (p, l, m) in enumerate(notes):
        a = st[i]; b = st[i + 1] if i + 1 < L and notes[i + 1][0] <= p + l else min(fin, a + l * B.T.eighth(bar * 2)); same = i + 1 < L and notes[i + 1][2] == m; d = max(.07, (b - a) - (.05 if same else -.012 if R.random() < .6 else .2 * (b - a)) * (1 if i + 1 < L else 0)); acc = (1.6 if l >= 2 else -.6) + R.normal(0, .8)
        for v, g, late in [(m, 1., 0.)] + ([(second[i], .7, R.uniform(0, .010))] if second and second[i] else []):
            for off, h in ((-.055, 1.), (.065, .85)): y = tone(v, d, db(a) + acc, slope(a), R, off); q = np.arange(len(y)) / SR; y = y * np.clip(q / .010, 0, 1) * np.clip((q[-1] - q) / .035, 0, 1) * (1 + .18 * np.exp(-q / .05)); B.add("kord", y, a + late, .16 * h * g * gain, -.12)
        for when, g in ((a - .012, 1.), (a + d, .55)): y = C[int(R.integers(len(C)))]; B.add("keys", y, when + R.normal(0, .003), .030 * g * R.uniform(.4, 1.2), -.2)
        if i in brush: y = tone(m + R.choice((-1, 1)), .05, db(a) - 3, 0, R); B.add("kord", y * np.hanning(len(y)), a - .035, .12 * gain, -.12)
    if left:
        K = -5; low = basses_(); e = B.T.eighth(bar * 2)
        for k, c in enumerate(left):
            r, t, f = CH[c]; root = (r + K) % 12 + 36; root += 12 if root < 40 else 0
            for p, what in ((0, root), (3, "chord")):
                a = B.when(bar + k, p, "hands") + R.normal(0, .004); v = .8 * loud * B.push(bar + k, p)
                if what == "chord":
                    for pc in {(z + K) % 12 for z in (r, t, f)}: z = min((o * 12 + pc for o in range(3, 7)), key=lambda q: abs(q - 58)); y = tone(z, .62 * e, -6 + 20 * np.log10(v), 0, R); q = np.arange(len(y)) / SR; B.add("kord", y * np.clip(q / .008, 0, 1) * np.clip((q[-1] - q) / .03, 0, 1), a, .075 * gain, .1)
                else: h_, x, _ = min(low, key=lambda q: abs(q[0] - what) + R.uniform(0, 1.5)); rr = 2 ** ((what - h_) / 12); n = min(int(1.5 * e * SR), int((len(x) - 2) / rr)); y = np.interp(np.arange(n) * rr, np.arange(len(x)), x); q = np.arange(n) / SR; B.add("kord", y * np.clip(q / .010, 0, 1) * np.clip((q[-1] - q) / .05, 0, 1), a, .045 * v * gain, .1)
                y = C[int(R.integers(len(C)))]; B.add("keys", y, a - .01, .035 * R.uniform(.5, 1.2), .15)
# ---- hands on a guitar: squeaks when the chord changes, a damped stroke now and then; and strings that really come one after another
HANDS = Path("/var/tmp/sega/hands")
@lru_cache(None)
def squeaks(): x, sr = sf.read(HANDS / "251763_450294.mp3"); x = x.mean(1) if x.ndim > 1 else x; h = sr // 100; e = np.sqrt(np.add.reduceat(x ** 2, np.arange(0, len(x) - h, h)) / h); g = np.flatnonzero(np.diff(np.r_[0, (e > .12 * e.max()).astype(int), 0])); return [x[a * h:b * h] / abs(x[a * h:b * h]).max() * np.hanning((b - a) * h) ** .3 for a, b in zip(g[::2], g[1::2]) if 4 < b - a < 45]
@lru_cache(None)
def damped(): x, sr = sf.read(HANDS / "353605_1289315.mp3"); x = x.mean(1) if x.ndim > 1 else x; i = int(np.argmax(abs(x) > .2 * abs(x).max())); return x[max(0, i - 80):] / abs(x).max()
LAST = {}
@as_("guitar")
def strum2(B, bar, chord, hand, gain=1., loud=.7):
    R = B.R; e = B.T.eighth(bar * 2)
    if LAST.get(id(B)) not in (None, chord) and R.random() < .6: s = squeaks()[int(R.integers(len(squeaks())))]; B.add("guitar", s, B.when(bar, 0, "hands") - .05 - len(s) / SR * .6, .012 * R.uniform(.4, 1.2), .3)
    LAST[id(B)] = chord
    for p, (down, v, l) in sorted(hand.items()):
        S = SHAPE[chord] if down else SHAPE[chord][::-1][:int(R.integers(3, 5))]; gap = R.uniform(.012, .021) if down else R.uniform(.008, .014); a = B.when(bar, p, "hands") - .35 * gap * len(S); v = v * loud * B.push(bar, p) * R.uniform(.85, 1.15)
        for i, (s, m) in enumerate(S):
            if R.random() < .05: continue
            y = plucked(s, m, l * e, float(np.clip(v * (1.08 - .06 * i) * R.uniform(.75, 1.2), .05, 1)), R, .11); B.add("guitar", y, a + gap * i * R.uniform(.7, 1.3), gain * (.75 if down else .6), .32)
        B.add("guitar", damped(), a, .010 * v * R.uniform(.5, 1.3), .32)                         # the flesh of the thumb
    for p in (1, 4):
        if p not in hand and R.random() < .4: B.add("guitar", damped(), B.when(bar, p, "hands"), .035 * loud * R.uniform(.4, 1.1), .32)
# ---- strokes that are allowed to ring, and air that's never quite silent
for k in ("tak", "ti"): L = [y for y in LIB[k] if len(y) > .15 * SR]; LIB[k] = [y * np.clip((len(y) - np.arange(len(y))) / (.45 * len(y)), 0, 1) ** 1.5 for y in L]
for k in ("bendir", "seeds"): LIB[k] = [y * np.clip((len(y) - np.arange(len(y))) / (.3 * len(y)), 0, 1) for y in LIB[k]]
def air(n, seed=5): r = np.random.default_rng(seed); z = r.normal(size=(n, 2)); z = .7 * z + .3 * z[:, ::-1]; z = sosfilt(butter(1, 500, fs=SR, output="sos"), z, axis=0) + .12 * sosfilt(butter(1, 5000, fs=SR, output="sos"), z, axis=0); g = 1 + .4 * np.interp(np.arange(n), np.linspace(0, n, 30), r.normal(size=30)); return z / rms(z) * g[:, None]
PLACES["keys"] = (3.0, 1.7, 1.0)
