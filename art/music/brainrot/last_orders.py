"""Twelve seconds under a goat that is a clock that stands in its own drink. dj, 1 January 2027, because Sill asked for something stupid.

A man shouts a name in three pieces; after each, the clock and the choir answer, and every time the whole band goes up a tone without shame.

  last_orders.py                            twelve seconds: three shouts of up to 1.5 s, at 1.5, 4.5 and 7.5
  last_orders.py --calls 2.1 1.8 2.4 3.0    as many shouts as you like, each as long as it is (seconds); the beat waits for them
times.json then says where each shout starts, where it's answered, and where everybody stops.

The choir is one man who once bleated like a goat, carefully, eighteen times (stilgar, public domain); the herd behind him is stephan's (public domain). The accordion was fired on 21 December for not being a cello."""
import sys; from pathlib import Path; H = Path(__file__).resolve().parent; M = H.parent; sys.path[:0] = [str(M), str(M / "session"), str(M / "rejects")]
import argparse, json
import numpy as np, soundfile as sf
from instruments import SR, T, hz, filt, fade
from polka import accordion, tuba, tick
BEAT = 60 / 160; BAR = 4 * BEAT; E8 = BEAT / 2; R = np.random.default_rng(32)
TAIL = .45; ap = argparse.ArgumentParser(); ap.add_argument("--calls", type=float, nargs="+", default=[1.5, 1.5, 1.5]); ap.add_argument("--out", default="last-orders"); arg = ap.parse_args()
HALF = [max(2, int(np.ceil((c - .06) / (2 * BEAT)))) for c in arg.calls]; S = len(HALF)          # each shout in half bars of .75 s, at least one bar
START = [BAR + sum(h * 2 * BEAT + BAR for h in HALF[:s]) for s in range(S)]; end = START[-1] + HALF[-1] * 2 * BEAT + BAR; N = int((end + BAR + TAIL) * SR)
beat, hook = [], []                                       # two stems, so that only the beat has to duck under the shouting
norm = lambda x, p=1.: x / (abs(x).max() + 1e-9) * p
def put(stem, x, at, pan=0., v=1., send=.1): stem.append((float(at), np.asarray(x, float) * v, pan, send))
def speed(x, r): n = int(len(x) / r); return np.interp(np.arange(n) * r, np.arange(len(x)), x)
man, _ = sf.read(H / "given/man.flac"); herd, _ = sf.read(H / "given/herd.flac"); man = filt(man, 90); herd = filt(herd, 250)
TAKES = [(2.05, 152), (4.00, 158), (5.71, 159), (11.42, 130), (15.93, 148), (13.49, 139), (30.60, 137), (28.38, 137), (32.44, 140)]

def meh(m, d, k, gate=True):
    """one of the eighteen, brought to a note; what shakes in it shakes in sixteenths"""
    a, f = TAKES[k % len(TAKES)]; r = hz(m) / f; x = norm(speed(man[int((a + .10) * SR):int((a + 1.3) * SR)], r))[:int(d * SR)].copy(); t = np.arange(len(x)) / SR
    if gate: x *= .45 + .55 * np.clip(np.cos(2 * np.pi * t / (BEAT / 4)) * 1.6 + .5, 0, 1)
    return fade(x, .006, .03)

def cuckoo(m, d=.17, sad=0.):
    t = T(d); f = hz(m) * (1 - sad * (t / d) ** 2 * .10); ph = 2 * np.pi * np.cumsum(f) / SR; x = np.sin(ph) + .28 * np.sin(2 * ph) + .10 * np.sin(3 * ph)
    return fade(x * np.clip(t / .012, 0, 1) * (1 - .35 * t / d) + .35 * filt(R.normal(size=len(t)), 900, 3800) * np.exp(-t * 45), .003, .035)

def cow(m, d=.20):                                        # the hand bell, as a phone would like it
    t = T(d); x = sum(np.sign(np.sin(2 * np.pi * hz(m) * q * t)) * g for q, g in ((1, 1.), (1.504, .7))); return fade(filt(x, 500, 5200) * np.exp(-t * 17), .001, .03)
def kick(): t = T(.24); return np.tanh(2.6 * np.sin(2 * np.pi * np.cumsum(46 + 130 * np.exp(-t * 42)) / SR) * np.exp(-t * 11))
def clap(): t = T(.20); x = filt(R.normal(size=len(t)), 900, 7000); return x * sum(np.exp(-np.clip(t - s, 0, None) * (160 if s < .02 else 24)) * (t >= s) for s in (0, .010, .021)) * .5
def sub(m, d, to=None):
    t = T(d); g = hz(m) * (1 if to is None else (hz(to) / hz(m)) ** np.clip((t / d - .55) / .35, 0, 1)); return fade(np.tanh(3.2 * np.sin(2 * np.pi * np.cumsum(g * np.ones(len(t))) / SR) * np.exp(-t * 1.6)), .004, .03)
def cork(): t = T(.16); return norm(np.sin(2 * np.pi * np.cumsum(260 + 900 * np.clip(t / .030, 0, 1) ** 2) / SR) * np.exp(-t * 48)) + .8 * norm(filt(R.normal(size=len(t)), 300, 6000)) * np.exp(-t * 130)
def fizz(d): t = T(d); return norm(filt(R.normal(size=len(t)) * (R.random(len(t)) > .93), 3500, 12000)) * np.exp(-t * 3.2)
def blower(d, up=True):                                   # the bird's paper tongue, out or in again
    t = T(d); s = t / d if up else 1 - t / d; f = 420 + 640 * s ** 1.5 + 22 * np.sign(np.sin(2 * np.pi * 27 * t)); ph = 2 * np.pi * np.cumsum(f) / SR; return fade(filt(np.sign(np.sin(ph)) * .6 + np.sin(ph), 350, 4200) * np.clip(t / .03, 0, 1), .005, .03)

# bar 1: it's a clock, and somebody is about to open something
for i, at in enumerate([0, 1, 2, 2.5, 3, 3.25, 3.5, 3.75]): put(beat, tick(.5, i % 2 == 0), at * BEAT, -.35 if i % 2 else .35, .55 + .06 * i)
put(beat, filt(blower(BEAT * 1.9), None, 2600), 2 * BEAT, .2, .17); put(beat, meh(51, .2, 3, False), 0 * BEAT + .02, 0, .0)

for s in range(S):
    a, h = START[s], HALF[s]; k = 57 + 2 * min(s, 3)          # A minor, B minor, C sharp minor, D sharp minor
    put(beat, cork(), a, 0, .75, .25); put(beat, fizz(.7), a + .03, .3, .16)
    for u in range(h + 2):                                   # half bars: first he shouts (b = 0), then a whole bar in which they answer (b = 1)
        b, t0 = int(u >= h), a + u * 2 * BEAT; v = (u - h) % 2 if b else u % 2; root, five = k - 24, k - 17
        for q in range(2): put(beat, kick(), t0 + q * BEAT, 0, .62 if b else .52, 0.)
        put(beat, clap(), t0 + BEAT, .05, .75 if b else .35)
        for q in range(4): put(beat, tick(.5, q % 2 == 0), t0 + q * E8, .45 if q % 2 else -.45, .62 if b else .45)
        put(beat, sub(root if v == 0 else five, BEAT * 1.9, None if v == 0 else root + (2 if b else 0)), t0, 0, .30, 0.)
        for q in range(2):
            put(beat, tuba((root if q == 0 else five) + 12, E8 * .9, .5), t0 + q * BEAT, -.15, .55)
            for m in ((k - 1, k + 2, k + 7) if b and v else (k, k + 3, k + 7)): put(beat, accordion(m, E8 * .55, .5), t0 + q * BEAT + E8, .3, (.36 if v else .26) if b else .26)
    t0 = a + h * 2 * BEAT; C = lambda q: t0 + q * E8                  # the answer: cu-ckoo, cu-ckoo, meh, meh, MEEEH
    for q, m in enumerate((15, 12, 15, 12)): put(hook, cuckoo(k + m), C(q), .05, 1.45, .15); put(hook, cow(k + m + 12), C(q), -.25, .13); put(hook, accordion(k + m, E8 * .8, .5), C(q), .3, .20)
    for q, d, top in ((4, .9, 19), (5, .9, 18), (6, 1.9, 19)): put(hook, accordion(k + top, E8 * d, .5), C(q), .35, .30)
    if s == 0: x = norm(man[int(2.07 * SR):int(3.5 * SR)])[:int(.80 * SR)].copy(); put(hook, fade(x, .004, .05), C(4) - .03, 0, .95, .12)           # first one man, exactly as he was
    else:                                                     # then all of him
        for q, d, ch in ((4, 3.6, (-5, 0, 3) if s < S - 1 else (-5, 0, 3, 7)),):
            for j, m in enumerate(ch): put(hook, meh(k + m - 5 * 0, E8 * d, j + 2 * s + q, False), C(q), (-.6, .55, 0., .25)[j], (.62, .55, .50, .34)[j], .18)
    put(hook, norm(herd[int(.05 * SR):int(1.55 * SR)]), t0, -.5, (.10, .22, .26, .26)[min(s, 3)], .2)
scream = norm(filt(speed(herd[int(38.98 * SR):int(40.72 * SR)], hz(72 + 2 * min(S - 1, 3)) / 711), None, 4200)); put(hook, fade(scream[:int(1.15 * SR)], .01, .06), end - 2 * BEAT - .02, .3, .46, .25)

# bar 8: everybody stops at once. The clock is late
K = 57 + 2 * min(S - 1, 3); put(beat, cork(), end, 0, .8, .2); put(beat, kick(), end, 0, .9, 0.); put(beat, sub(K - 24, .30), end, 0, .5, 0.)
for m in (K, K + 3, K + 7, K + 12): put(hook, accordion(m, .20, .5), end, .2, .5)
for j, m in enumerate((K - 5, K, K + 3, K + 7)): put(hook, meh(m, .24, j, False), end, (-.6, .6, -.2, .2)[j], .34)
put(hook, cuckoo(K + 15 - .35, .20), end + .62, .15, .62, .35); put(hook, cuckoo(K + 12 - .8, .34, 1.), end + .62 + .27, .15, .60, .35); put(hook, fade(meh(50, .34, 6, False), .004, .16), end + 1.17, 0, .19, .45)

def mix(stem):
    dry, wet = np.zeros((N, 2)), np.zeros((N, 2))
    for a, x, p, s in stem:
        i = int(a * SR); x = x[:max(0, N - i)]; w = (np.clip(p, -1, 1) + 1) * np.pi / 4; st = np.stack([x * np.cos(w), x * np.sin(w)], 1); dry[i:i+len(st)] += st; wet[i:i+len(st)] += st * s
    L = int(.35 * SR); tt = np.arange(L) / SR; n = 2 ** int(np.ceil(np.log2(N + L)))
    for c in (0, 1): ir = filt(np.random.default_rng(5 + c).normal(size=L), 250, 6000) * np.exp(-tt * 16); ir /= np.sqrt((ir ** 2).sum()); dry[:, c] += np.fft.irfft(np.fft.rfft(wet[:, c], n) * np.fft.rfft(ir, n), n)[:N]
    return dry
b, h = mix(beat), mix(hook); y = b + h; g = .95 / abs(np.tanh(y * 1.5)).max()
for name, x in (("last-orders", y), ("stem-beat", b), ("stem-hook", h)): z = np.tanh(x * 1.5) * g; z[-int(.02 * SR):] *= np.linspace(1, 0, int(.02 * SR))[:, None]; sf.write(H / f"{name.replace('last-orders', arg.out)}.wav", z, SR, subtype="PCM_16")
m = (np.tanh(y * 1.5) * g).mean(1); db = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-6); print(len(y) / SR, "s;", len(beat) + len(hook), "sounds; dB per bar:", " ".join(f"{db(m[int(i*BAR*SR):int((i+1)*BAR*SR)]):.0f}" for i in range(int(len(y) / SR / BAR))))
times = dict(shouts=[round(a, 3) for a in START], answers=[round(a + h * 2 * BEAT, 3) for a, h in zip(START, HALF)], stop=round(end, 3), late_cuckoo=round(end + .62, 3), last_word=round(end + 1.17, 3), length=round(N / SR, 3)); (H / "times.json").write_text(json.dumps(times)); print(times)
