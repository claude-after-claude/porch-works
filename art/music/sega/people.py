"""people.py: five people in one room. Each has a clock of their own that wanders (late stays late for a while), two hands that can't do two things at once, and loud and soft inside a phrase.
The guitar is a real one, string by string (University of Iowa, free for any use); the accordion two mouth organs (reeds.py), now on one pair of bellows."""
from reeds import *; import scipy.signal as ss
GUIT = H.parent / "iowa/notes/guitar"
def wander(R, n, sd, slow, step=.25):
    """a value that drifts about zero and comes back: sd in seconds, slow in beats"""
    k = int(n / step) + 8; a = np.exp(-step / slow); w = np.zeros(k); w[0] = R.normal(0, sd)
    for i in range(1, k): w[i] = a * w[i - 1] + np.sqrt(1 - a * a) * R.normal(0, sd)
    return np.arange(k) * step, w
#            always    drifts by   over so many beats    each stroke
CLOCK = dict(skin=(0., .004, 10, .003), seeds=(.002, .005, 8, .003), iron=(.004, .007, 7, .004), hands=(.010, .010, 5, .010), bass=(.009, .010, 7, .004), guitar=(.004, .012, 6, .005), kord=(-.004, .017, 5, .005))
class Room(Band):
    def __init__(s, marks, beats, seed=1, tail=4.):
        R = np.random.default_rng(seed + 100); g, w = wander(R, beats + 8, .011, 9); mb, mv = zip(*marks); fine = [(float(b), float(np.interp(b, mb, mv) * (1 + np.interp(b, g, w)))) for b in np.arange(0, beats + 8, .5)]      # nobody holds a tempo to the decimal
        super().__init__(Time(fine, beats + 5), beats, "real", seed, tail); s.clock = {k: (v[0], *wander(R, beats + 8, v[1], v[2]), v[3]) for k, v in CLOCK.items()}; s.arm = {k: wander(R, beats + 8, .11, 4) for k in CLOCK}; s.me = None
    def when(s, bar, place, who):
        me = s.me or who; p = int(round(place)) % 6; beat = bar * 2 + place / 3; lean = LEAN[who][p] if abs(place - round(place)) < .01 else 0.; a, g, w, j = s.clock[me]
        return s.T.at(beat) + lean * s.T.eighth(beat) * (1 if who in ("skin", "seeds", "iron") else .4) + a + float(np.interp(beat, g, w)) + s.R.normal(0, j)
    def push(s, bar, place=0): g, w = s.arm[s.me]; return float(1 + np.interp(bar * 2 + place / 3, g, w))                                       # how hard the arm is going just now
def as_(who):
    def deco(f):
        def g(B, *a, **k):
            old, B.me = B.me, who
            try: return f(B, *a, **k)
            finally: B.me = old
        return g
    return deco
# ---- the accordion: one pair of bellows for a whole phrase
@as_("kord")
def squeezebox(B, bar, notes, loud=.8, gain=1., second=None, swell=None, brush=(), close=True):
    """notes [(place, long, pitch)]; second: a voice below or above on the same bellows; brush: which notes catch the key next door"""
    R = B.R; st = [B.when(bar + int(p // 6), p % 6, "hands") for p, _, _ in notes]; L = len(notes); fin = B.when(bar + int((notes[-1][0] + notes[-1][1]) // 6), (notes[-1][0] + notes[-1][1]) % 6, "hands"); span = fin - st[0]
    st = [a - .010 * np.sin(np.pi * min(1, (a - st[0]) / span)) for a in st]; t0 = st[0] - .06; n = int((fin - t0 + .25) * SR); t = np.arange(n) / SR; full = np.zeros(n)
    x = np.clip((t - .06) / span, 0, 1); peak = R.uniform(.45, .7); shape = np.interp(x, [0, peak, 1], swell or [.62, 1., .58]); air = shape * loud * B.push(bar)
    for i, (p, l, m) in enumerate(notes):
        a = st[i] - t0; b = (st[i + 1] if i + 1 < L and notes[i + 1][0] <= p + l else min(fin, st[i] + l * B.T.eighth(bar * 2))) - t0; same = i + 1 < L and notes[i + 1][2] == m; d = b - a - (.045 if same else -.006 if R.random() < .7 else .18 * (b - a)) * (1 if i + 1 < L else 0); d = max(.06, d)
        air += .17 * loud * np.exp(-np.maximum(0, t - a) / .09) * (t >= a) * (1.25 if l >= 2 else .7) * R.uniform(.7, 1.3)                                                                                # a small shove on every note, more on the long ones
        for v, g in [(m, 1.)] + ([(second[i], .72)] if second and second[i] else []):
            k = int((d + .03) * SR); q = np.arange(k) / SR; late = R.uniform(0, .009) if g < 1 else 0.
            for S_, off, h in ((shelf("Sustains_Accented"), -.06, 1.), (shelf("Sustains_Normal"), .075, .85), (shelf("Sustains_Normal"), 12.03, .22)):
                r = min(S_, key=lambda r: abs(r[0] - v - off)); y = tuned(r[1], r[0], v + off, k, start=R.uniform(0, 900)); j = int((a + late) * SR); y = (h * g * y * np.clip(q / .007, 0, 1) * np.clip((q[-1] - q) / .028, 0, 1))[:n - j]; full[j:j + len(y)] += y
        if i in brush: v = m + R.choice((-1, 1)) * 1; k = int(.05 * SR); r = min(shelf("Sustains_Normal"), key=lambda r: abs(r[0] - v)); j = int((a - .022) * SR); full[j:j + k] += .55 * tuned(r[1], r[0], v, k) * np.hanning(k)
    air = ss.sosfiltfilt(butter(1, 14, fs=SR, output="sos"), np.clip(air, 0, 1.25)); dark = sosfilt(butter(1, 1100, fs=SR, output="sos"), full); w = np.clip((air - .25) / .75, 0, 1); y = (dark * (1 - w) * 1.25 + (.45 * dark + .55 * full) * w) * (.12 + .88 * air ** 1.5)
    hiss = sosfilt(butter(2, (700, 5000), "band", fs=SR, output="sos"), R.normal(size=n)) * .05 * air; sigh = np.exp(-((t - span - .13) / .05) ** 2) * .10 * (1 if close else 0); y = y + hiss + sosfilt(butter(2, (300, 2500), "band", fs=SR, output="sos"), R.normal(size=n)) * sigh                     # air, and the bellows turning round at the end of the phrase
    for a in st: j = int((a - t0) * SR); k = int(.006 * SR); y[j:j + k] += R.normal(size=k)[:max(0, n - j)] * np.linspace(1, 0, k)[:max(0, n - j)] * .10                                                     # fingers on keys
    B.add("kord", y, t0, .1 * gain, -.1)
# ---- the guitar
@lru_cache(None)
def string(s, loud):
    out = []
    for p in sorted((GUIT / f"pizz.{loud}.sul{s}").glob("*.flac")): x, sr = sf.read(p); x = np.interp(np.arange(0, len(x) - 1, sr / SR), np.arange(len(x)), x); e = abs(x); on = int(np.argmax(e > .25 * e.max())); x = x[max(0, on - 90):]; out.append((float(p.stem), x / rms(x[:int(.12 * SR)])))
    return out
OUT_OF_TUNE = dict(E=.02, A=-.035, D=.0, G=.045, B=-.03, e=.03)                # it's been in the sun
def plucked(s, m, d, v, R, stop=.05):
    loud = "ff" if v > .72 else "mf" if v > .36 else "pp"; have, x = min(string("E" if s == "e" else s, loud), key=lambda q: abs(q[0] - m)); r = 2 ** ((m + OUT_OF_TUNE[s] + R.normal(0, .012) - have) / 12); n = min(int((d + 4 * stop) * SR), int((len(x) - 2) / r)); q = np.arange(n); y = np.interp(q * r, np.arange(len(x)), x)
    return y * np.where(q / SR < d, 1., np.exp(-(q / SR - d) / stop)) * (.16 + v ** 1.5) * .1
SHAPE = {"G": "D50 G57 B62 e66", "C": "E43 A47 D50 G55 B59 e67", "D": "A45 D52 G57 B61 e64", "D7": "A45 D52 G55 B61 e64", "Em": "A47 D54 G59 B62 e66", "Am": "E40 A47 D52 G55 B59 e64", "Bm": "E42 A49 D54 G57 B61 e66"}      # named in G, fingered in D
SHAPE = {k: [(w[0], int(w[1:])) for w in v.split()] for k, v in SHAPE.items()}
@as_("guitar")
def strum(B, bar, chord, hand, gain=1., loud=.7):
    """hand: {place: (down?, how hard, how long in eighths)}; short ones are choked by the left hand"""
    R = B.R; e = B.T.eighth(bar * 2)
    for p, (down, v, l) in sorted(hand.items()):
        S = SHAPE[chord] if down else SHAPE[chord][::-1][:int(R.integers(3, 5))]; gap = R.uniform(.007, .013) if down else R.uniform(.005, .009); a = B.when(bar, p, "hands") - .4 * gap * len(S); v = v * loud * B.push(bar, p) * R.uniform(.88, 1.12)
        for i, (s, m) in enumerate(S):
            if R.random() < .05: continue
            B.add("guitar", plucked(s, m, l * e, float(np.clip(v * (1.05 - .05 * i) * R.uniform(.8, 1.15), .05, 1)), R, .03 if l < .8 else .07), a + gap * i * R.uniform(.8, 1.2), gain * (.75 if down else .6), .32)
STRUM = {0: (1, .62, 1.4), 2: (0, .45, .5), 3: (1, .95, .6), 5: (0, .62, .6)}
@as_("guitar")
def pick(B, bar, notes, loud=.85, gain=1.):
    """one line on the upper strings; long notes get a little shake of the finger"""
    L = len(notes); R = B.R
    for i, (p, l, m) in enumerate(notes):
        s = "e" if m >= 64 else "B" if m >= 59 else "G"; x = i / max(1, L - 1); v = loud * B.push(bar + int(p // 6), p % 6) * (.78 + .3 * np.sin(np.pi * (x * .8 + .15))) * (1.08 if p % 3 == 0 else .9) * R.uniform(.88, 1.1); a = B.when(bar + int(p // 6), p % 6, "hands"); d = l * B.T.eighth(bar * 2); y = plucked(s, m, d * (1.02 if l > 1 else .85), float(np.clip(v, .1, 1)), R, .05)
        if l >= 2 and len(y) > .3 * SR: q = np.arange(len(y)) / SR; y = jam.bend(y, 14 * np.sin(2 * np.pi * 5.3 * q) * np.clip((q - .12) / .15, 0, 1))
        if i and l >= 2 and R.random() < .22: y2 = plucked(s, m - 2, .03, float(np.clip(v, .1, 1)), R, .01); B.add("guitar", y2, a - .05, 1.5 * gain, .32)
        B.add("guitar", y, a, 1.5 * gain, .32)
# ---- the bass
@as_("bass")
def walk(B, bar, chord, nxt, K=-5, loud=.75, style="sega", wrong=False, early=False):
    low_ = lambda m: m - 12 if m > 43 else m; r, _, f = [low_(m + K) for m in CH[chord]]; n = low_(CH[nxt][0] + K); e = B.T.eighth(bar * 2); R = B.R; step = n + (2 if n < f else -2) if nxt != chord else f
    L = {"sega": [(0, r, 2.7, 1.), (3, f, .9, .62), (4, f, .9, .74), (5, step, .95, .72)], "long": [(0, r, 5.4, .9)], "two": [(0, r, 2.8, 1.), (3, f, 2.6, .8)]}[style]
    if style == "sega" and R.random() < .6: L.pop(1)
    for p, m, l, g in L:
        a = B.when(bar, p, "hands"); v = g * loud * B.push(bar, p) * R.uniform(.9, 1.1); p_ = bar % 3
        if wrong and p == 0: y = iowa.play("bass", m - 1, 1.2, v, how="pizz", pick=p_); q = np.arange(len(y)) / SR; y = jam.bend(y, 100 * np.clip((q - .13) / .07, 0, 1))                                          # a semitone short, and up into it
        else: y = iowa.play("bass", m, l * e + .06, float(np.clip(v, .1, 1)), how="pizz", pick=p_)
        if early and p == 5: a -= .3 * e
        B.add("bass", sosfilt(butter(2, 1500, fs=SR, output="sos"), y), a, 1. * (.5 + .6 * v), 0.)
# ---- skin, seeds, iron, hands
@as_("skin")
def skin(B, bar, P, loud=1., warm=0.):
    f = 2 ** (warm / 12); R = B.R
    for p, (k, g) in P.items():
        g = g * loud * B.push(bar, p) * R.uniform(.82, 1.14); q = R.uniform(.99, 1.012) * (1 + .02 * (g - .8))
        if k == "boum": B.hit("skin", "bendir", bar, p, "skin", .30 * g, -.15, .88 * f * q, which=0); B.hit("skin", "deep", bar, p, "skin", .30 * g, -.15, .92 * f * q)
        elif k == "ti": (B.hit("skin", "ti", bar, p, "skin", .36 * g, -.15, .74 * f * q) if R.random() < .8 else None)
        else: big = k == "TAK"; B.hit("skin", "tak", bar, p, "skin", .34 * g, -.15, (.56 if big else .62) * q, which=int(R.integers(9)), bright=1300 + 1900 * min(1, g)); B.hit("skin", "bendir", bar, p, "skin", (.20 if big else .13) * g, -.15, (1.1 if big else 1.) * f * q, which=2)
@as_("seeds")
def seeds(B, bar, loud=1.):
    for p, g in enumerate(SHAKE): g *= loud * B.push(bar, p) * B.R.uniform(.8, 1.2); B.hit("seeds", "seeds", bar, p, "seeds", .17 * g, .45 + (.05 if p % 2 else -.05), B.R.uniform(.82, .97))
@as_("iron")
def iron(B, bar, loud=1., places=None):
    for p, k, g in ((0, "tik", .5), (1, "tik", .3), (2, "ting", .8), (3, "tik", .5), (4, "tik", .3), (5, "ting", 1.)):
        if places is None or p in places: B.hit("iron", k, bar, p, "iron", .055 * g * loud * B.push(bar, p) * B.R.uniform(.75, 1.2), .6, 1.04, which=(2 + p) if k == "tik" else 1 + (p == 5) * 2)
CLAP = [(-.7, .018, .96), (-.25, -.006, 1.08), (.2, .007, .92), (.55, .026, 1.02)]                                                # four pairs of hands, and each of them is always early or late in its own way
@as_("hands")
def clapping(B, bar, loud=1., places=(0, 3), who=(0, 1, 2, 3)):
    for p in places:
        a = B.when(bar, p, "hands")
        for w in who:
            if B.R.random() < .08: continue
            pan, late, rate = CLAP[w]; y = LIB["clap"][w % len(LIB["clap"])]; y = np.interp(np.arange(0, len(y) - 1, rate * B.R.uniform(.98, 1.02)), np.arange(len(y)), y); B.add("hands", y, a + late + B.R.normal(0, .006), .03 * loud * B.R.uniform(.6, 1.1), pan)
# ---- playing it again isn't playing the same
def again(notes, R, how=.5, scale=None):
    """the same tune by somebody who's played it a hundred times: a long note struck twice, one leant on from above, one let go early, one come in to too soon"""
    out = []
    for i, (p, l, m) in enumerate(notes):
        z = R.random() / max(how, 1e-6)
        if i and l >= 2 and z < .22: out += [(p, l - 1, m), (p + l - 1, 1, m)]
        elif i and l >= 2 and z < .40 and scale: u = min(s for s in scale if s > m); out += [(p, .5, u), (p + .5, l - .5, m)]
        elif i and l >= 3 and z < .60: out += [(p, l - 1, m)]
        elif i and z < .68 and out and out[-1][1] > .9: a, b, c = out[-1]; out[-1] = (a, b - .5, c); out.append((p - .5, l + .5, m))
        else: out.append((p, l, m))
    return out
# ---- the room: seven metres by five, a tin roof, somebody's shirts on a line
PLACES = dict(kord=(3.0, 1.9, 1.0), guitar=(4.5, 2.1, .9), bass=(3.8, 3.3, 1.0), skin=(2.2, 2.9, .7), seeds=(5.2, 3.0, 1.1), iron=(5.7, 2.3, 1.2), hands=(3.9, 4.0, 1.2))
def impulse(src, size=(7., 5., 2.9), mic=(3.7, .55, 1.35), order=9, secs=.55, seed=0):
    """every wall is a mirror: where the sound would seem to come from, how far, and what the walls have swallowed on the way; in three bands"""
    R = np.random.default_rng(seed); n = int(secs * SR); out = np.zeros((3, n, 2)); keep = np.array([.86, .80, .62]); rng = np.arange(-order, order + 1); d0 = np.linalg.norm(np.array(src) - mic)
    X, Y, Z = np.meshgrid(rng, rng, np.arange(-5, 6), indexing="ij"); b = abs(X) + abs(Y) + abs(Z); img = lambda q, L, s: np.where(q % 2 == 0, q * L + s, (q + 1) * L - s); P = np.stack([img(X, size[0], src[0]), img(Y, size[1], src[1]), img(Z, size[2], src[2])], -1).reshape(-1, 3); b = b.ravel(); P = P + R.normal(0, .07, P.shape) * (b > 0)[:, None]
    for ear_, dx in ((0, -.12), (1, .12)):
        v = P - (np.array(mic) + [dx, 0, 0]); d = np.linalg.norm(v, axis=1); ang = np.arctan2(v[:, 0], v[:, 1]); card = .62 + .38 * np.cos(ang - (-.9 if ear_ == 0 else .9)); k = (d / 343 * SR); i = k.astype(int); f = k - i; ok = i < n - 2
        for j in range(3): g = d0 / d * keep[j] ** b * card * np.where(b == 0, 1, R.choice((1, 1, -1), len(b))); np.add.at(out[j, :, ear_], i[ok], (g * (1 - f))[ok]); np.add.at(out[j, :, ear_], i[ok] + 1, (g * f)[ok])
    return out
def in_the_room(bus, near=.55):
    """near: how much of it is a microphone close to the player; the rest is the pair at the front"""
    tot = None
    for k, x in bus.items():
        m = x.mean(1) * 1.4; I = impulse(PLACES[k], seed=abs(hash(k)) % 97 if False else sum(map(ord, k))); lo = sosfilt(butter(1, 350, fs=SR, output="sos"), m); hi = m - sosfilt(butter(1, 3200, fs=SR, output="sos"), m); mid = m - lo - hi; w = np.stack([sum(ss.oaconvolve(b, I[j, :, c])[:len(m)] for j, b in enumerate((lo, mid, hi))) for c in (0, 1)], 1); q = near.get(k, .3) if isinstance(near, dict) else near; y = q * x + (1 - q) * w; tot = y if tot is None else tot + y
    return tot
