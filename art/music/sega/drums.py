"""drums.py: ravanne, maravanne, triangle and hands, from single strokes that people have given away, in time as measured off real séga drummers (strokes.py). Places are counted in eighths from the bass stroke: 0 1 2 3 4 5."""
import json, numpy as np; from pathlib import Path; from scipy.signal import butter, sosfilt, fftconvolve
H = Path(__file__).resolve().parent; SR = 44100; LIB = {}
for f in sorted((H / "lib").glob("*.npy")): LIB.setdefault(f.stem[:-2], []).append(np.load(f).astype(float))
META = json.loads((H / "lib.json").read_text()); rms = lambda x: np.sqrt((x ** 2).mean() + 1e-15)
for k, v in LIB.items(): LIB[k] = [y / rms(y[:int(.05 * SR)]) for y in v]                     # equally loud in the first 50 ms
# how far off their places they come, in eighths, and how much that wanders (Rainbow Group, Delhi 1993, 483 bars)
LEAN = dict(skin=(-.03, -.07, .0, .035, -.055, .03), seeds=(.0, -.117, .0, .0, -.108, -.006), iron=(.0, -.11, .0, .0, -.11, .0), hands=(.0, 0, 0, .0, 0, 0)); WANDER = dict(skin=(.02, .06, .045, .035, .06, .035), seeds=(.035,) * 6, iron=(.025,) * 6, hands=(.05,) * 6)
class Time:
    """beats (three eighths) to seconds, with a tempo that drifts: marks [(beat, bpm), ...]"""
    def __init__(s, marks, beats): g = np.arange(0, beats + 8, 1 / 24); b, v = zip(*marks); d = 60 / np.interp(g, b, v) / 24; s.g, s.t = g, np.r_[0, np.cumsum(d)[:-1]]; s.b, s.v = b, v
    def at(s, beat): return float(np.interp(beat, s.g, s.t))
    def eighth(s, beat): return 20 / float(np.interp(beat, s.b, s.v))
class Band:
    def __init__(s, time, beats, lean="real", seed=1, tail=3.): s.T, s.lean, s.R = time, lean, np.random.default_rng(seed); s.N = int((time.at(beats) + tail + .5) * SR); s.bus = {}; s.start = .35
    def add(s, bus, y, t, gain, pan=0.):
        b = s.bus.setdefault(bus, np.zeros((s.N, 2))); a = int((t + s.start) * SR)
        if a < 0 or a >= s.N: return
        y = y[:s.N - a]; b[a:a + len(y), 0] += y * gain * np.sqrt((1 - pan) / 2); b[a:a + len(y), 1] += y * gain * np.sqrt((1 + pan) / 2)
    def when(s, bar, place, who):
        """bar of two beats, place in eighths (may be a fraction: a sixteenth leans half as much)"""
        beat = bar * 2 + place / 3; p = int(round(place)) % 6; e = s.T.eighth(beat)
        if s.lean == "none": o = 0.
        elif s.lean == "random": q = int(s.R.integers(6)); o = LEAN[who][q] * s.R.choice((-1, 1)) + s.R.normal(0, WANDER[who][q])
        else: o = (LEAN[who][p] if abs(place - round(place)) < .01 else .5 * (LEAN[who][int(place) % 6] + LEAN[who][(int(place) + 1) % 6])) + s.R.normal(0, WANDER[who][p])
        return s.T.at(beat) + o * e
    def hit(s, bus, kind, bar, place, who, gain, pan=0., rate=1., which=None, bright=None):
        L = LIB[kind]; y = L[int(s.R.integers(len(L))) if which is None else which % len(L)]; rate *= s.R.uniform(.985, 1.015)
        if rate != 1: y = np.interp(np.arange(0, len(y) - 1, rate), np.arange(len(y)), y)
        if bright: y = sosfilt(butter(1, bright, fs=SR, output="sos"), y)
        s.add(bus, y, s.when(bar, place, who), gain * s.R.uniform(.9, 1.1), pan)
BAR = {0: ("boum", 1.), 1: ("ti", .2), 2: ("tak", .42), 3: ("TAK", .85), 4: ("ti", .24), 5: ("TAK", .8)}                 # hard and soft as measured: 0 in the bass, 3 and 5 on the skin's edge, 2 between, 1 and 4 a fingertip
def ravanne(B, bar, bar_pattern=BAR, loud=1., warm=0., pan=-.15):
    """warm: semitones the skin stands above its rest; it's been by the fire"""
    f = 2 ** (warm / 12)
    for p, (k, g) in bar_pattern.items():
        if k == "boum": B.hit("skin", "bendir", bar, p, "skin", .27 * g * loud, pan, .92 * f * B.R.uniform(.985, 1.02), which=0); B.hit("skin", "deep", bar, p, "skin", .16 * g * loud, pan, 1.1 * f); B.hit("skin", "ti", bar, p, "skin", .05 * g * loud, pan, .8 * f)
        elif k == "TAK": B.hit("skin", "tak", bar, p, "skin", .42 * g * loud, pan, .66 * f, bright=5200); B.hit("skin", "bendir", bar, p, "skin", .10 * g * loud, pan, 1.16 * f, which=2)
        elif k == "tak": B.hit("skin", "tak", bar, p, "skin", .44 * g * loud, pan, .72 * f, bright=3500); B.hit("skin", "bendir", bar, p, "skin", .09 * g * loud, pan, 1.05 * f, which=2)
        elif B.R.random() < .65: B.hit("skin", "ti", bar, p, "skin", .36 * g * loud, pan, .8 * f)
SHAKE = (.3, .5, .8, .3, .55, 1.)
def maravanne(B, bar, loud=1., pan=.35):
    for p, g in enumerate(SHAKE): B.hit("seeds", "seeds", bar, p, "seeds", .17 * g * loud, pan + (.06 if p % 2 else -.06), B.R.uniform(.85, .95))
def triangle(B, bar, loud=1., pan=.1):
    for p, k, g in ((0, "tik", .5), (1, "tik", .35), (2, "ting", .8), (3, "tik", .5), (4, "tik", .35), (5, "ting", 1.)): B.hit("iron", k, bar, p, "iron", .055 * g * loud, pan, 1.04, which=(2 + p) if k == "tik" else 1 + (p == 5) * 2)
def claps(B, bar, loud=1., places=(0, 3)):
    for p in places:
        for i in range(5): B.hit("hands", "clap", bar, p, "hands", .03 * loud * B.R.uniform(.5, 1), B.R.uniform(-.8, .8), B.R.uniform(.9, 1.12))
def yard(x, secs=.55, wet=.16, seed=4):
    """a yard with a wall on one side"""
    r = np.random.default_rng(seed); n = int(secs * 1.4 * SR); t = np.arange(n) / SR; out = np.zeros_like(x)
    for c in (0, 1): z = r.normal(size=n) * 10 ** (-3 * t / secs); z = sosfilt(butter(1, 4200, fs=SR, output="sos"), z); z[:int(.012 * SR)] = 0; z[int((.021 + .006 * c) * SR)] += 9; z /= np.sqrt((z ** 2).sum()); out[:, c] = fftconvolve(x[:, c] * .6 + x[:, 1 - c] * .4, z)[:len(x)]
    return x + wet * out
def finish(x, loud=.11):
    """only the peaks are held, nothing's squashed"""
    x = x * loud / rms(x[int(.1 * len(x)):int(.9 * len(x))]); e = abs(x).max(1); k = int(.004 * SR); from_ = np.maximum.accumulate(np.r_[np.zeros(0), e]) if False else e; g = np.minimum(1, .92 / np.maximum(1e-9, np.array([0]) + from_)); import scipy.ndimage as nd; g = nd.minimum_filter1d(g, 2 * k); g = nd.uniform_filter1d(g, 2 * k); return x * g[:, None]
