"""The band for the elephant that draws its own bath. dj, 1 January 2027. Blind: written before the name was unfolded.

The rubber duck has the tune, a real tuba has the elephant (one person at the University of Iowa, alone in a room, 1990s), the boots are full. Each time the
duck answers, the water has risen, until they all play under it. Then somebody pulls the plug, and the music goes down the drain. On top, a mouse is asleep.

  own_bath.py                          three shouts of up to 2 s
  own_bath.py --calls 3.4 3.1 3.3      as many as you like, each as long as it is (seconds)
bath-times.json says where each shout starts, where it's answered, when the plug is pulled, and when it's quiet."""
import argparse, json, sys; from pathlib import Path; H = Path(__file__).resolve().parent; M = H.parent; sys.path[:0] = [str(M), str(M / "session"), str(M / "rejects")]
import numpy as np, soundfile as sf
from instruments import SR, T, hz, filt, fade
from polka import accordion
import iowa
BEAT = 60 / 118; BAR = 4 * BEAT; E8 = BEAT / 2; R = np.random.default_rng(7)
ap = argparse.ArgumentParser(); ap.add_argument("--calls", type=float, nargs="+", default=[2.0, 2.0, 2.0]); ap.add_argument("--out", default="own-bath"); arg = ap.parse_args()
HALF = [max(2, int(np.ceil((c - .06) / (2 * BEAT)))) for c in arg.calls]; S = len(HALF)
START = [BAR + sum(h * 2 * BEAT + BAR for h in HALF[:s]) for s in range(S)]; plug = START[-1] + HALF[-1] * 2 * BEAT + BAR; N = int((plug + BAR) * SR)
beat, hook = [], []
norm = lambda x, p=1.: x / (abs(x).max() + 1e-9) * p
def put(stem, x, at, pan=0., v=1., send=.1): stem.append((float(at), np.asarray(x, float) * v, pan, send))

def duck(m, d=.15, sad=0.):
    """a rubber duck: one small whistle in a hollow belly. It slides up into its note, stays there, and tips over at the end; then the belly breathes in.
    (Twice the ear heard a dog. A note that goes up and straight down again is a yap; a duck holds it.)"""
    d = max(d, .17); t = T(d); s = t / d; f = hz(m + 12) * 2 ** ((-5 * np.exp(-t / .016) + 2.5 * np.clip((s - .82) / .18, 0, 1) - sad * 9 * s ** 2) / 12); ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph + .5 * np.sin(ph)) + .10 * np.sin(2 * np.pi * np.cumsum(f * 2.01) / SR) + .07 * norm(filt(R.normal(size=len(t)), 3000, 11000)); x = fade(x * np.clip(t / .010, 0, 1), .004, .012)
    u = T(.06); return np.concatenate([x, .16 * norm(filt(R.normal(size=len(u)), 1800, 6000)) * np.sin(np.pi * u / .06)])
def boot(wet):                                            # a heavy foot, and what the boot is full of
    t = T(.34); x = np.tanh(2.2 * np.sin(2 * np.pi * np.cumsum(50 + 95 * np.exp(-t * 34)) / SR) * np.exp(-t * 11)); q = filt(R.normal(size=len(t)), 350, 3800) * np.exp(-((t - .07) / .035) ** 2) * (.6 + .4 * np.sin(2 * np.pi * np.cumsum(38 - 60 * t) / SR))
    return x + norm(q) * wet
def slap(wet): t = T(.22); return norm(filt(R.normal(size=len(t)), 700, 7500) * (np.exp(-t * 55) + wet * .6 * np.exp(-((t - .05) / .03) ** 2)))
def bloop(m): t = T(.11); return np.sin(2 * np.pi * np.cumsum(hz(m) * (1 + .9 * (t / .11) ** 2)) / SR) * np.exp(-t * 26) * np.clip(t / .002, 0, 1)
def trunk(m, d):                                          # the trunk: a real trumpet, pushed up from below and shaken, as they do it
    x = norm(iowa.play("trumpet", m, d + .35, .9)); n = int(d * SR); s = np.linspace(0, 1, n); r = 2 ** ((-9 * (1 - np.clip(s / .28, 0, 1)) ** 1.5 + .8 * np.sin(2 * np.pi * 11 * s * d) * np.clip(s * 3 - 1, 0, 1) - 5 * np.clip((s - .8) / .2, 0, 1) ** 2) / 12); k = np.cumsum(r); k = k[k < len(x) - 1]; y = np.interp(k, np.arange(len(x)), x)
    return fade(filt(np.tanh(2. * y * (1 + .45 * np.sin(2 * np.pi * 47 * np.arange(len(y)) / SR))), None, 3600) * .8, .01, .09)
def pour(d, a=.3): t = T(d); x = filt(R.normal(size=len(t)), 400, 5000) * (.7 + .3 * filt(R.normal(size=len(t)), hi=9) * 60); return fade(norm(x) * np.clip(t / a, 0, 1), .01, .2)

def real(name, a, d):                                     # water that is water (the-lock/given, CREDITS.md there)
    import subprocess; x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a), "-t", str(d + .05), "-i", str(M / "the-lock/given" / name), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "f4").astype(float); assert len(x) > SR, name; n = int((d + .05) * SR)
    while len(x) < n: k = int(.4 * SR); w = np.linspace(0, 1, k); x = np.concatenate([x[:-k], x[-k:] * (1 - w) + x[:k] * w, x[k:]])          # too short: round again, without a seam
   
    x = filt(x, 120); return fade(x[:int(d * SR)] / (np.sqrt((x ** 2).mean()) + 1e-9) * .12, .15, .2)
WET = real("Welling-rivulet-in-the-woods.ogg", 2, plug); ramp = np.interp(np.arange(len(WET)) / SR, [0, .15, BAR - .1, BAR + .1, START[-1], plug], [0, 4.2, 3.4, .8, 1.8, 2.6]); put(beat, np.clip(WET * ramp, -.9, .9), 0, 0, 1., 0.)
put(hook, real("Suikinkutsu-LS100112.ogg", 1, 2.2) * 3.0, plug + 1.1, .2, 1., .2)

# bar 1: the tap is on, and the boots come down the corridor
[put(beat, bloop(66 + 3 * i), .25 + .21 * i, (-1) ** i * .4, .34, .3) for i in range(3)]
for q in range(4): put(beat, boot(.35), q * BEAT, (-.3, .3)[q % 2], .30 + .12 * q)
for q, m in ((3.5, 72),): put(beat, duck(m, .09), q * BEAT, .2, .3)
TUNE = ((0, .14, 12), (1, .14, 12), (2, .14, 16), (3, .14, 12), (4, .34, 19))      # in eighths of the answer; then the trunk has the last word
for s in range(S):
    a, h = START[s], HALF[s]; k = 53; lvl = s / max(1, S - 1)                        # F major; lvl: how high the water is
    for u in range(h + 2):
        b, t0 = int(u >= h), a + u * 2 * BEAT; v = u % 2
        for q in range(2):
            put(beat, boot(.35 + .4 * lvl), t0 + q * BEAT, (-.25, .25)[q], .80 if b else .68, .04); put(beat, norm(iowa.play("tuba", k - (12 if q == 0 else 17) + (0 if v == 0 else (2 if q == 0 else 3)), BEAT * .62, .9)), t0 + q * BEAT, 0, .62 if b else .50, .05)
            for m in ((0, 4, 7) if v == 0 else (2, 5, 10) if not b else (0, 4, 10)): put(beat, accordion(k + m, E8 * .5, .5), t0 + q * BEAT + E8, .3, .26 if b else .20)
        put(beat, slap(.3 + .5 * lvl), t0 + BEAT, -.05, .34 if b else .20)
        for q in range(int(1 + 3 * lvl) + b): put(beat, bloop(R.integers(64, 84)), t0 + R.uniform(0, 2 * BEAT), R.uniform(-.7, .7), .20 + .14 * lvl, .2)
    t0 = a + h * 2 * BEAT
    for q, d, m in TUNE: put(hook, duck(k + m + 12, d), t0 + q * E8, .1, .50, .12); put(hook, accordion(k + m, d + .05, .5), t0 + q * E8, .3, .16)
    put(hook, trunk(k + 12 + (0, 2, 4)[min(s, 2)], .80), t0 + 5.2 * E8, -.15, .46, .3)
for u in range(2):                                        # a last bar for the drain to eat
    for m in (41, 53, 57, 60, 65): put(hook, accordion(m, 1.9 * BEAT, .6), plug + u * 2 * BEAT, 0, .34)
    put(beat, norm(iowa.play("tuba", 41, 1.9 * BEAT, .9)), plug + u * 2 * BEAT, 0, .6)

def mix(stem, n):
    dry, wet = np.zeros((n, 2)), np.zeros((n, 2))
    for a, x, p, s in stem:
        i = int(a * SR); x = x[:max(0, n - i)]; w = (np.clip(p, -1, 1) + 1) * np.pi / 4; st = np.stack([x * np.cos(w), x * np.sin(w)], 1); dry[i:i+len(st)] += st; wet[i:i+len(st)] += st * s
    L = int(.4 * SR); tt = np.arange(L) / SR; nn = 2 ** int(np.ceil(np.log2(n + L)))                  # a small tiled room
    for c in (0, 1): ir = filt(np.random.default_rng(5 + c).normal(size=L), 300, 7000) * np.exp(-tt * 11); ir /= np.sqrt((ir ** 2).sum()); dry[:, c] += np.fft.irfft(np.fft.rfft(wet[:, c], nn) * np.fft.rfft(ir, nn), nn)[:n]
    return dry
def water(x):                                             # from answer to answer further under: duller, and it sways
    n = len(x); lv = np.zeros(n)
    for s in range(S): lv[int((START[s] + HALF[s] * 2 * BEAT - .2) * SR):] = (.12, .68, 1.)[min(s, 2)] if S == 3 else s / max(1, S - 1)
    w = int(.5 * SR); lv = np.convolve(np.pad(lv, (w, 0), "edge")[:n + w], np.ones(w) / w, "valid")[:n].clip(0, 1); t = np.arange(n) / SR; sway = np.arange(n) + 90 * lv * np.sin(2 * np.pi * 2.6 * t) + 30 * lv * np.sin(2 * np.pi * 7.1 * t)
    return np.stack([(lambda y, lo: y * (1 - lv) ** .6 + lo * 1.35 * lv ** .6)(y, filt(y, None, 1150)) for y in (np.interp(sway, np.arange(n), x[:, c]) for c in (0, 1))], 1)
def drain(x):                                             # the plug: everything slower and lower, in gulps, until there's nothing left
    i = int(plug * SR); head, tail = x[:i], x[i:]; d = 1.9; t = T(d); r = (1 - t / d) ** 1.5 * .95 + .05; k = np.cumsum(r); gulp = .35 + .65 * np.clip(np.sin(2 * np.pi * np.cumsum(3.2 + 5.5 * (t / d) ** 2) / SR) * 1.5 + .4, 0, 1)
    return np.concatenate([head, np.stack([np.interp(k, np.arange(len(tail)), tail[:, c]) for c in (0, 1)], 1) * (gulp * np.clip((d - t) / .25, 0, 1))[:, None]])
b, h = drain(water(mix(beat, N))), drain(mix(hook, N) * .55 + water(mix(hook, N)) * .45)
last = []; q0 = plug + 1.9                                # glugs while it runs out, then quiet, then the top of the picture
for i in range(9): x = .15 + 1.65 * (i / 9) ** .8; put(last, np.sin(2 * np.pi * np.cumsum(hz(40 + 3 * i) * (1 + 1.3 * (T(.10) / .10) ** 2)) / SR) * np.exp(-T(.10) * 22) * np.clip(T(.10) / .004, 0, 1), plug + x, (-1) ** i * .2, .5, .3)
put(last, duck(66, .24, .8), q0 + .55, .1, .20, .25)
t = T(.95); up = np.clip(t / .5, 0, 1); snore = filt(R.normal(size=len(t)), 500, 3200) * (.5 + .5 * np.sign(np.sin(2 * np.pi * 31 * t))) * np.sin(np.pi * up) ** .8 * (t < .5) * 1.1; whistle = np.sin(2 * np.pi * np.cumsum(1900 - 900 * np.clip((t - .55) / .4, 0, 1)) / SR) * np.sin(np.pi * np.clip((t - .55) / .4, 0, 1)) * .30
put(last, norm(snore) * .75 + whistle * .7, q0 + 1.05, 0, .46, .2); n = int((q0 + 2.2) * SR); l = mix(last, n); pad = lambda x: np.pad(x, ((0, n - len(x)), (0, 0)))
b, h = pad(b), pad(h) + l; y = b + h; assert np.isfinite(y).all(); g = .95 / abs(np.tanh(y * 1.5)).max()
pre = "" if arg.out == "film" else arg.out + "-"
for name, x in ((arg.out, y), (pre + "stem-beat", b), (pre + "stem-hook", h)): sf.write(H / f"{name}.wav", np.tanh(x * 1.5) * g, SR, subtype="PCM_16")
m = (np.tanh(y * 1.5) * g).mean(1); db = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-6); print(round(n / SR, 2), "s; dB per second:", " ".join(f"{db(m[i*SR:(i+1)*SR]):.0f}" for i in range(n // SR)))
times = dict(shouts=[round(a, 3) for a in START], answers=[round(a + h * 2 * BEAT, 3) for a, h in zip(START, HALF)], plug=round(plug, 3), quiet=round(q0, 3), last_squeak=round(q0 + .55, 3), snore=round(q0 + 1.05, 3), length=round(n / SR, 3)); (H / "bath-times.json").write_text(json.dumps(times)); print(times)
if arg.out == "film": (H / "times.json").write_text(json.dumps(dict(shouts=times["shouts"], answers=times["answers"], stop=times["plug"], late_cuckoo=times["last_squeak"], last_word=times["snore"], length=times["length"])))      # in the goat's words, for Sill's cut.py
