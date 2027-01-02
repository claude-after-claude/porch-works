"""Ding (A Career). The lamp in the hall of our house struck one note every three seconds, 112 times a turn, until somebody with ears came through and said it wasn't adding much.
Here it looks for another job. It never changes: the same note, the same strength, every 3.086 seconds from the first second to the last. The program checks. Only what's around it changes."""
import os; os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
from pathlib import Path
import numpy as np, soundfile as sf
from scipy.signal import oaconvolve, resample_poly
H = Path(__file__).resolve().parent; M = H.parent; sys.path[:0] = [str(M)]
import instruments as I, iowa
from instruments import SR, hz
P = 3 * 45360 / 44100; T0 = 2.0; LAST = 69; N = int((T0 + LAST * P + 7) * SR); rng = np.random.default_rng(112); BOX = range(36, 40)      # there was a boxing match here. "Round one!" ding "End of round one!". Two listeners who didn't know of each other said it was the quiz show's joke again, and it was
at = lambda k, s=0.: T0 + (k - len(BOX) * (k >= BOX.stop)) * P + s
def filt(x, lo=None, hi=None): return I.filt(x, lo, hi) if x.ndim == 1 else np.stack([I.filt(x[:, c], lo, hi) for c in (0, 1)], 1)
src = (M / "lily-pads/harps.py").read_text(); exec(src[src.index("def pluck"):src.index("STEP =")])
src = Path.home().joinpath("projects/radio-lagon/player.py").read_text(); exec(src[src.index("def sea("):src.index('return (np.tanh(x * .22) * .6).astype("f4")')] + 'return (np.tanh(x * .22) * .6).astype("f4")')
#           from ding, seconds of echo, how bright it is, how much of it; and what the room does to everything in it (lowest, highest)
ROOMS = dict(house=(0, 1.6, 4000, .22, None, None), street=(7, .5, 1800, .10, None, 5200), office=(9, .35, 5200, .16, 90, 9000), lift=(16, .22, 3800, .30, 160, 6500), kitchen=(23, .4, 6000, .14, None, None), studio=(31, .9, 7000, .16, None, None),
             concert=(40, 2.0, 4200, .20, None, None), office2=(46, .35, 5200, .16, 90, 9000), sea=(55, 3.2, 1500, .16, None, None))
START = {k: v[0] for k, v in ROOMS.items()}; names = list(ROOMS); bus = {k: np.zeros((N, 2)) for k in ROOMS}; END = {a: START[b] for a, b in zip(names, names[1:])} | {"sea": LAST + 3}
def room(k): return [n for n in names if START[n] <= k][-1]
def put(x, t, where, g=1., pan=0.):
    i = int(t * SR); b = bus[where]; x = x[:max(0, N - i)]
    if x.ndim == 1: a = (pan + 1) * np.pi / 4; x = np.stack([x * np.cos(a), x * np.sin(a)], 1)
    b[i:i+len(x)] += x * g
def rec(f, a=0., d=None):
    x, sr = sf.read(f, always_2d=True); x = x[int(a * sr):int((a + d) * sr) if d else None]; x = resample_poly(x, SR, sr, axis=0) if sr != SR else x
    return x if x.shape[1] == 2 else np.repeat(x, 2, 1) * .7071
def fade(x, a, b): x = x.copy(); n, m = int(a * SR), int(b * SR); w = np.ones(len(x)); w[:n] *= np.linspace(0, 1, n); w[len(x)-m:] *= np.linspace(1, 0, m); return x * (w if x.ndim == 1 else w[:, None])
SAY, OUT = Path(os.environ.get("DING_SAY", H / "say")), Path(os.environ.get("DING_OUT", H / "ding.wav"))                     # other voices can be tried without touching the play
SAID = []
def grave(x, to=-22.1):                                                                               # a deep voice as loud on paper as a light one is 3.5 dB weaker to an ear, and worse on a phone (Clément heard it). A little more where the words are, then as loud as the ear counts it
    X = np.fft.rfft(x); f = np.maximum(np.fft.rfftfreq(len(x), 1 / SR), 1.); X *= 10 ** ((5.5 * np.exp(-(np.log2(f / 1700) / 1.5) ** 2) - 2.5 / (1 + (f / 170) ** 4)) / 20)
    A = 12194 ** 2 * f ** 4 / ((f ** 2 + 20.6 ** 2) * np.sqrt((f ** 2 + 107.7 ** 2) * (f ** 2 + 737.9 ** 2)) * (f ** 2 + 12194 ** 2)) / .7943
    y = np.fft.irfft(X, len(x)); on = (abs(x) > .02).sum(); return y * 10 ** ((to - 10 * np.log10((np.fft.irfft(X * A, len(x)) ** 2).sum() / on)) / 20)
def say(n, k, s=.45, g=1., pan=0., until=None):                                            # s seconds after ding k; or until="ding": the next ding cuts it off
    x, sr = sf.read(SAY / f"{n}.flac"); x = resample_poly(x, SR, sr); x = x / np.sqrt((x[abs(x) > .02] ** 2).mean()) * .085; x = grave(x) if n in ("i2", "i3", "i5", "i7") else grave(x, -24.6) if n in ("a3", "a4", "a4b") else x          # the one who answers in the first scene half whispers: 3 to 4 dB weaker to an ear than the guest (-25.5), Clément heard that too
   
    if until == "ding": x = x[:-int(.05 * SR)]; s = P - len(x) / SR; x = fade(x, 0, .004)
    assert until or s + len(x) / SR < P - .12, (n, "doesn't fit", s + len(x) / SR); SAID.append(n); put(x, at(k, s), room(k), g, pan)
noise = lambda s: rng.normal(size=int(s * SR)); tt = lambda s: np.arange(int(s * SR)) / SR
def tick(f=2200, g=.1, d=.03): t = tt(d); return (rng.normal(size=len(t)) * .6 + np.sin(2 * np.pi * f * t)) * np.exp(-t * 160) * g
# the house ------------------------------------------------------------------------------------------------------------------------------------------------------
bar = 60; hall = rec(M / "eleven-rooms/out/hall.wav", (bar * 3 + 2) * P / 3 - T0, T0 + 6 * P + 2.2); hall = fade(hall, 1.5, .05); put(hall, 0, "house", .55)              # the hall as it is now, with the ding back where it used to be
say("a1", 1, pan=.3); say("a2", 2, pan=.3); say("a2b", 3, .6, pan=.3); say("a3", 4, .9, pan=-.25); say("a4", 5, 1.3, pan=-.25); say("a4b", 6, .4, pan=-.25)
# the street -----------------------------------------------------------------------------------------------------------------------------------------------------
d = rec(H / "given/cellar-door.flac"); e = np.abs(d).max(1); j = int(np.argmax(e)); d = d[max(0, j - int(.5 * SR)):j + int(1.2 * SR)]; put(fade(d / abs(d).max(), .02, .5), at(7, .15), "street", .16)
w = filt(np.stack([noise(2 * P + 1), noise(2 * P + 1)], 1), 200, 900); put(fade(w * (.5 + .5 * np.sin(tt(2 * P + 1) * 1.1))[:, None], .8, .6), at(7), "street", .012)
# the job centre -------------------------------------------------------------------------------------------------------------------------------------------------
def pen(t, s, r):                                                                           # somebody writes something down
    u = 0
    while u < s: L = rng.uniform(.05, .16); x = I.filt(noise(L), 2500, 7000) * np.hanning(int(L * SR)); put(x, t + u, r, .05 * rng.uniform(.6, 1.2), -.15); u += L + rng.uniform(.01, .09)
for r, a, b in (("office", 9, 16), ("office2", 46, 55)): put(fade(filt(np.stack([noise((b - a) * P)] * 2, 1), 90, 400), .05, .05), at(a), r, .006); t = tt((b - a) * P); put(fade(np.sin(2 * np.pi * 100 * t) + .5 * np.sin(2 * np.pi * 200 * t), .05, .05), at(a), r, .0035)
say("b1", 9); say("b2", 10); say("b3", 11); say("b4", 12); pen(at(13, .5), 1.7, "office"); say("b5", 14, .9); say("b6", 15)
# the lift -------------------------------------------------------------------------------------------------------------------------------------------------------
t = tt(7 * P); put(fade((np.sin(2 * np.pi * 58 * t) + .6 * np.sin(2 * np.pi * 116.6 * t) + .3 * np.sin(2 * np.pi * 233 * t)) * .5 + I.filt(noise(7 * P), 100, 700) * .5, .1, .03), at(16), "lift", .020)
for b, (lo, up) in enumerate((((50, (66, 69, 73)), (43, (66, 69, 71)), (40, (62, 67, 71)), (45, (64, 67, 71))) * 2)[:7]):                                              # there has to be music in a lift
    for q, m in ((0, lo), (1.5, lo + 7), (2, lo)): put(pluck(m, .4, .2, .6), at(16 + b, q * P / 4), "lift", .10, -.2)
    for q in (1, 2.5, 3.5): [put(pluck(m, .3, .5, .35), at(16 + b, q * P / 4 + .01 * j), "lift", .065, .25) for j, m in enumerate(up)]
for q, l, m in ((0, 1.5, 81), (1.5, .5, 78), (2, 2, 73), (4, 1.5, 78), (5.5, .5, 76), (6, 2, 71), (8, 1.5, 79), (9.5, .5, 76), (10, 2, 71), (12, 1, 74), (13, 1, 76), (14, 2, 73), (16, 1.5, 81), (17.5, .5, 78), (18, 2, 73), (20, 1.5, 78), (21.5, .5, 76), (22, 2, 71), (24, 2, 79)): put(iowa.play("flute", m, l * P / 4, .35), at(16, q * P / 4), "lift", .16, .1)
for k, n in zip(range(16, 23), ("c1", "c2", "c3", "c5", "c6", "c8", "c10")): say(n, k, .22, .9)
say("c4", 18, 1.75, pan=.35); say("c7", 20, 1.75, pan=.35); say("c9", 21, 1.3, 1.1, pan=.35)
# the kitchen ----------------------------------------------------------------------------------------------------------------------------------------------------
def cooks(k, a, k2): s = (k2 - k) * P - a; t = tt(s); put(tick(300, .5, .06), at(k, a - .04), "kitchen", .5); put(fade((np.sin(2 * np.pi * 100 * t) + .7 * np.sin(2 * np.pi * 200 * t + 1) + .35 * np.sin(2 * np.pi * 300 * t)) * (1 + .15 * np.sin(2 * np.pi * 1.7 * t)) * .5 + I.filt(noise(s), 200, 2200) * .5, .15, .01), at(k, a), "kitchen", .035)
def opens(k, a): put(tick(700, .6, .08), at(k, a), "kitchen", .45); put(tick(420, .5, .08), at(k, a + .06), "kitchen", .4)
cooks(23, .1, 24); say("d1", 24, .4); opens(24, 1.7); say("d2", 25, .5); cooks(25, 1.9, 26); say("d3", 26, .4); opens(26, 1.8); say("d4", 27, .6); cooks(27, 1.8, 28); opens(28, .7); say("d5", 29, .7)
# the television -------------------------------------------------------------------------------------------------------------------------------------------------
clap = rec(M / "horn-concerto/hall/hall.flac"); m0 = len(clap); lv = np.sqrt((clap[:m0 // 4410 * 4410].reshape(-1, 4410, 2) ** 2).mean((1, 2))); on = np.flatnonzero(lv > .45 * lv.max()); clap = clap[on[0] * 4410:(on[-1] + 1) * 4410]; k = int(.4 * SR); w = np.linspace(0, 1, k)[:, None]
while len(clap) < 20 * SR: clap = np.concatenate([clap[:-k], clap[-k:] * np.sqrt(1 - w) + clap[:k] * np.sqrt(w), clap[k:]])
clap /= np.sqrt((clap ** 2).mean())
def claps(k, a, s, g): put(fade(clap[int(rng.uniform(0, 3) * SR):][:int(s * SR)], .12, s * .55), at(k, a), room(k), g)
for q, m in enumerate((69, 73, 76, 81)): [put(np.sign(np.sin(2 * np.pi * hz(m + z) * tt(.5 if q == 3 else .11))) * np.exp(-tt(.5 if q == 3 else .11) * 5), at(30, P - .52 + q * .13), "studio", .018, .2 * z / 7) for z in (0, .06, -12)]
say("e1", 31, .42); say("e2", 32, .3, 1.15); claps(32, .5, 1.6, .035); say("e3", 32, until="ding"); say("e4", 33, .3, 1.15); claps(33, .5, 1.8, .045); say("e5", 33, until="ding"); say("e4", 34, .3, 1.15); claps(34, .5, 1.3, .045); say("e6", 34, 1.45, pan=-.4); say("e7", 35, .3, 1.25); claps(35, .5, P - .55, .075)
# the concert ----------------------------------------------------------------------------------------------------------------------------------------------------
swell = lambda k: .13 + .19 * (k - 40) ** 1.35 / 4
for k, ch in ((40, (50, 57, 62, 66)), (41, (47, 54, 62, 66)), (42, (43, 55, 62, 67)), (43, (40, 55, 64, 67)), (44, (45, 57, 61, 64, 67))):
    for m in ch: d = P + .25 if k < 44 else 1.42; x = iowa.play("cello" if m < 58 else "violins", m, d, .45); put(fade(x, .35 if k == 40 else .12, .25 if k < 44 else .03) * np.linspace(swell(k), swell(k + 1), len(x)), at(k), "concert", .75 if m < 58 else .42, (m - 56) / 30)
say("g1", 40, .38, 1.15); say("g2", 41, .5, 1.05); say("g3", 42, .4, 1.15); say("g4", 43, .3, 1.25); say("g5", 44, .3, 1.35); say("g6", 45, 1.15, .8)
for m in (33, 45, 50, 57, 62, 66, 69, 74): x = iowa.play("violins" if m > 60 else "cello" if m > 36 else "tuba", m, .30, .9); put(fade(x, .004, .10), at(44, 1.42), "concert", .75, (m - 55) / 40)      # everybody, once, together. And then it's the triangle's turn
b = np.sin(2 * np.pi * 73 * tt(.7) * (1 + .02 * np.exp(-tt(.7) * 20))) * np.exp(-tt(.7) * 7); put(b, at(44, 1.42), "concert", .30)
# the job centre again -------------------------------------------------------------------------------------------------------------------------------------------
say("h1", 46); say("h2", 47); say("h3", 48); pen(at(50, .4), .5, "office2"); say("h4", 50, 1.2); say("h5", 51, .6); say("h6", 52, .9); say("h7", 54, .5)
# the sea --------------------------------------------------------------------------------------------------------------------------------------------------------
L = (LAST - 55) * P + 9; s = sea(5, int(L) + 8).astype(float)[4 * SR:][:int(L * SR)]; u = np.arange(len(s)) / SR; put(fade(s, .6, 5.) * np.interp(u, [0, 8 * P - .6, 8 * P + .4, 10 * P - .3, 10 * P + 2.2], [1, 1, .42, .42, 1])[:, None], at(55), "sea", .42)      # the sea holds its breath for the last question, and for the answer
en = rec(H / "given/seffle.flac", 200, 11 * P + 6); en = filt(en, 60, 2600); en /= np.sqrt((en ** 2).mean()); t = np.arange(len(en)) / SR; near = np.interp(t, [0, 4, 6, 20, 24, 32, t[-1]], [.15, 1, .72, .72, .42, .12, 0]); put(en * near[:, None], at(55, .3), "sea", .030)
fog = rec(M / "whole-factory/given/Original-foghorn-at-East-Brother-Island-Lighthouse.flac"); fe = np.abs(fog).mean(1); j = int(np.argmax(np.convolve(fe[::441], np.ones(200) / 200, "same"))) * 441; fog = fog[max(0, j - 2 * SR):j + 3 * SR]; fog = filt(fog / abs(fog).max(), 60, 700); put(fade(fog, .4, 1.5), at(56, .6), "sea", .05, -.5); put(fade(fog, .4, 1.5), at(66, .8), "sea", .035, -.6)
say("i1", 57, .6, 1.25, .25); say("i2", 58, .9, 1.03, -.2); say("i3", 59, .35, 1.0, -.2); say("i4", 60, .6, 1.25, .25); say("i5", 61, .5, 1.22, -.2); say("i6", 63, .7, 1.4, .25); say("i7", 64, 1.0, 1.22, -.2)
CH = {60: (35, 54, 62, 66), 61: (43, 59, 62, 66), 62: (40, 55, 59, 66), 63: (42, 57, 61, 66), 64: (43, 55, 62, 71), 65: (47, 59, 66, 74), 66: (40, 59, 67, 71), 67: (45, 57, 62, 64), 68: (38, 57, 62, 66)}     # the ding is an A. Under every one of them there's something else, so it's a different A each time
for k, ch in CH.items():
    g = np.interp(k, [60, 63, 65, 68], [.3, .5, .85, .7])
    for j, m in enumerate(ch): put(pluck(m, .42 * (1 - .06 * j), .4, P + 1.2), at(k, .07 * j), "sea", .34 * g, -.3 + .2 * j)
    x = iowa.play("cello", ch[0] + (12 if ch[0] < 40 else 0), P + .3, .35); put(fade(x, .7, .7), at(k), "sea", .30 * g * (k > 63), .1)
# and the ding ---------------------------------------------------------------------------------------------------------------------------------------------------
ding = np.zeros(int(3.3 * SR)); b, f = I.bell(81, 2.06, .20) * .30, I.felt(69, 2.06, .22) * .42; ding[:min(len(b), len(ding))] += b[:len(ding)]; ding[:min(len(f), len(ding))] += f[:len(ding)]; ding = fade(ding, 0, .3); ding *= .30 / abs(ding).max()
ks = [k for k in range(LAST + 1) if k not in BOX]; struck = [at(k) for k in ks]
for k, t in zip(ks, struck): put(ding, t, room(k), 1.)
assert np.allclose(np.diff(struck), P)
# every place has its own walls, and stops when the next one starts ------------------------------------------------------------------------------------------------
mix = np.zeros((N, 2)); T = np.arange(N) / SR
for r, (k0, sec, hi, wet, lo_, hi_) in ROOMS.items():
    a, b = at(k0) - (.52 if r == "studio" else 0) - .02, at(END[r]) - .02; a = 0 if r == "house" else a; i0, i1 = max(0, int((a - .1) * SR)), min(N, int((b + .2) * SR)); x = bus[r][i0:i1]
    ir = np.random.default_rng(len(r)).normal(size=(int(sec * SR), 2)) * np.exp(-np.arange(int(sec * SR)) / SR * 6.5 / sec)[:, None]; ir = filt(ir, 200, hi); ir /= np.sqrt((ir ** 2).sum(0))
    y = x + wet * np.stack([oaconvolve(x[:, c], ir[:, c])[:len(x)] for c in (0, 1)], 1)
    if lo_ or hi_: y = filt(y, lo_, hi_)
    q = T[i0:i1]; g = np.clip((q - a) / .02, 0, 1) * np.clip((b - q) / .02, 0, 1) if r != "sea" else np.clip((q - a) / .02, 0, 1); mix[i0:i1] += y * g[:, None]
total = int((at(LAST) + 6) * SR); mix = mix[:total]; mix = np.tanh(mix * 1.7) / 1.05; mix *= np.minimum(1, (total / SR - np.arange(total) / SR) / 3.5)[:, None]; sf.write(OUT, mix, SR, subtype="PCM_16")
unsaid = [l.split("|")[0] for l in open(H / "lines.txt") if l.strip() and l[0] != "#" and l.split("|")[0] not in SAID]
print(f"{total / SR:.1f} s, {len(struck)} dings, all {P:.4f} s apart; loudest {abs(mix).max():.2f}; not said: {unsaid}"); print({r: round(at(k[0]), 1) for r, k in ROOMS.items()})
