"""The band for a cassowary on skates. dj, 1 January 2027. Blind: written from three lengths, before the name was unfolded.

A waltz, because of the ice. Each time he answers he jumps: once round, then twice round. Each time he lands, the ice sings, and the second time it sings a good
deal more, so everybody knows what's coming. Then the third jump. A cassowary can't fly. Nobody has told him.

  skates.py --calls 3.46 4.51 3.13 [--out film]     each shout as long as it is (seconds)
skates-times.json says when what happens."""
import argparse, json, sys; from pathlib import Path; H = Path(__file__).resolve().parent; M = H.parent; sys.path[:0] = [str(M), str(M / "session"), str(M / "rejects")]
import numpy as np, soundfile as sf
from instruments import SR, T, hz, filt, fade
from polka import accordion
from band import put, mix, finish, norm
import iowa
BEAT = .38; BAR = 3 * BEAT; R = np.random.default_rng(3); G = 55
ap = argparse.ArgumentParser(); ap.add_argument("--calls", type=float, nargs="+", default=[2.0, 2.0, 2.0]); ap.add_argument("--out", default="skates"); arg = ap.parse_args()
BARS = [max(2, int(np.ceil((c - .06) / BAR))) for c in arg.calls]; S = len(BARS); TURNS = [1 + min(s, S - 2) if s < S - 1 else 0 for s in range(S)]      # the last one: for ever
LEN = [(3 if n == 1 else 4) if n else 2 for n in TURNS]; START = []; a = 2 * BAR
for b, l in zip(BARS, LEN): START.append(a); a += (b + l) * BAR
ANS = [s + b * BAR for s, b in zip(START, BARS)]; hup3 = ANS[-1] + BAR + BEAT; beat, hook, sky = [], [], []
sweep = lambda f: np.sin(2 * np.pi * np.cumsum(f) / SR)

def glide(d, v=1.):                                       # one long push on one blade
    t = T(d); x = filt(R.normal(size=len(t)), 2200, 8500) * (.8 + .2 * np.sin(2 * np.pi * 31 * t)); return norm(x) * np.sin(np.pi * np.clip(t / d, 0, 1) ** .55) ** 1.4 * v
def ice(size):                                            # a frozen lake, cracking: the high part of the sound arrives first. That's why it goes pyew
    d = .22 + .5 * size; t = T(d); f = 260 + 7200 * np.exp(-t * (26 - 12 * size)); return norm(sweep(f) + .5 * sweep(f * 1.51)) * np.exp(-t * (9 - 4 * size)) * np.clip(t / .002, 0, 1)
def creak(): t = T(.35); f = 420 + 160 * np.sin(2 * np.pi * 2.3 * t); return norm(sweep(f) * (np.sin(2 * np.pi * np.cumsum(38 + 30 * t) / SR) > .55)) * np.sin(np.pi * t / .35)
def boom(v=1.):                                           # what a cassowary says: so low that you have it in your stomach before you hear it
    t = T(.62); p = 2 * np.pi * np.cumsum(58 - 14 * t / .62) / SR; x = np.sin(p) + .6 * np.sin(2 * p) + .45 * np.sin(3 * p) + .2 * np.sin(5 * p); return np.tanh(1.6 * x * (.62 + .38 * np.sin(2 * np.pi * 24 * t))) * np.clip(t / .03, 0, 1) * np.exp(-t * 4.2) * v
def whirl(up=0., d=BEAT):                                 # once round
    t = T(d); u = t / d; c = (500 + 1700 * np.sin(np.pi * u) ** 2) * 2 ** up; n = filt(R.normal(size=len(t)), 300, 9000); x = n * (.5 + .5 * np.sin(2 * np.pi * np.cumsum(c) / SR)); return norm(filt(x, 400, 6500)) * np.sin(np.pi * u) ** 1.3
def zip_up(m, d=.16): x = iowa.play("violin", m, .5, .9, how="pizz"); k = np.cumsum(2 ** (np.clip(np.arange(len(x)) / (d * SR), 0, 1) ** 1.3)); k = k[k < len(x) - 1]; return norm(np.interp(k, np.arange(len(x)), x))
V = lambda m, d, v=.7: fade(norm(iowa.play("clarinet", m, d + .1, v)[int(.05 * SR):]), .012, .06)
FL = lambda m, d, v=.6: norm(iowa.play("flute", m, d, v))
def real(name, a, d, slow=1., lo=None, hi=None):          # a recording, as slow as it's asked for (given/CREDITS-ice.txt)
    x, sr = sf.read(H / "given" / f"{name}.flac"); x = x[int(a * sr):int((a + d) * sr)]; x = np.interp(np.arange(0, len(x) - 1, sr / SR / slow), np.arange(len(x)), x); return norm(fade(filt(x, lo, hi) if lo or hi else x, .001, .08))
CH = dict(G=((43, 38), (59, 62, 67)), D=((38, 45), (60, 62, 66)), C=((48, 43), (60, 64, 67)), E=((40, 47), (59, 64, 67)), A=((45, 40), (57, 61, 67)))
def waltz(t0, ch, k, v=.6, beats=3, chick=True):          # boom, chick, chick
    b, c = CH[ch]; put(beat, norm(iowa.play("bass", b[k % 2], .5, .9, how="pizz")), t0, 0, v * 1.0, .05); put(beat, boom(.55), t0, 0, v * .55, .03)
    if chick:
        for q in range(1, beats):
            for m in c: put(beat, norm(iowa.play("violin", m, .2, .6, how="pizz")), t0 + q * BEAT, .25, v * .26, .14); put(beat, accordion(m, BEAT * .4, .4), t0 + q * BEAT, -.25, v * .10, .1)
    put(beat, glide(BAR * .92), t0 + .04, (-.6, .6)[k % 2], v * .36, .15)
for k in range(2): waltz(k * BAR, "G", k, .42 + .1 * k)
# each run-up: (bar 1 in quarters, the note he jumps from). Scale degrees in G, from the G above the middle
deg = lambda d: 67 + 12 * (d // 7) + (0, 2, 4, 5, 7, 9, 11)[d % 7]
RUN = (((2, 3, 4), 5), ((3, 4, 5), 6), ((4, 5, 6), 7))
def tada(t0, v): [(put(hook, norm(iowa.play('violin', m, .3, .8, how='pizz')), t0, e, .40 * v, .3), put(hook, accordion(m, .16, .5), t0, e, .16 * v, .25)) for m, e in ((deg(2), -.3), (deg(4), .1), (deg(7), .3))]
for s in range(S):
    seq = ("G", "E", "C", "D", "G", "C", "D"); nb = BARS[s]
    for k in range(nb): waltz(START[s] + k * BAR, "D" if k == nb - 1 else seq[k], k, .74)
    a = ANS[s]; (q1, top), nt = RUN[min(s, 2)], TURNS[s]; waltz(a, ("G", "C", "G")[min(s, 2)], 0, .84); waltz(a + BAR, "D", 1, .84, chick=False)
    for q, d in enumerate(q1):
        put(hook, V(deg(d), BEAT * 1.15), a + q * BEAT, -.2, .40, .35); put(hook, norm(iowa.play('violin', deg(d), .4, .8, how='pizz')), a + q * BEAT, .2, .40, .3); put(hook, FL(deg(d) + 12, BEAT * 1.0), a + q * BEAT, .3, .26, .35)
    put(hook, V(deg(top), BEAT * .9, .9), a + BAR, -.2, .46, .3); put(hook, FL(deg(top) + 12, BEAT * .8), a + BAR, .3, .26, .3)
    hup = a + BAR + BEAT; put(hook, zip_up(deg(top)), hup, 0, .60, .3); put(hook, glide(.13), hup - .02, 0, .40, .2)
    if nt:                                                # round, and down again
        for q in range(nt): put(hook, whirl(.25 * q), hup + (1 + q) * BEAT, (-.5, .5)[q % 2], .50, .25); [put(hook, FL(deg(top + 2 * j) + 12, BEAT / 3), hup + (1 + q + j / 3) * BEAT, .2, .24, .3) for j in range(3)]
        land = a + (LEN[s] - 1) * BAR; put(hook, boom(1.), land, 0, .62, .1); put(hook, norm(iowa.play("tuba", 31, .5, .9)), land, 0, .42, .1)
        t = T(.18); put(hook, norm(filt(R.normal(size=len(t)), 900, 9000)) * np.exp(-t * 30), land, 0, .50, .2); put(hook, real('ice-crack', .24, .50 if nt == 1 else .95, 1. if nt == 1 else 1.35), land + .04, .2, .55 if nt == 1 else .95, .5); put(hook, ice(.25 if nt == 1 else .8), land + .10, .4, .22 if nt == 1 else .36, .9)
        if nt > 1: put(hook, ice(.5), land + .46, -.7, .24, 1.); put(hook, real('ice-crack', .70, .25, 1.6), land + .80, .9, .30, 1.)
        for q in (1, 2): tada(land + q * BEAT, 1.)
# the third: nobody comes down
q = hup3 + BEAT
for i in range(8): far = i / 7; put(sky, whirl(.22 * i, BEAT * (1 - .03 * i)), q, .6 * np.sin(i * 1.7) * (1 - far), .50 * (1 - far) ** 1.5 + .025, .15 + 1.1 * far); [put(sky, FL(min(93, deg(5 + i + 2 * j)), BEAT / 3, .5), q + j / 3 * BEAT, 0, (.22 * (1 - far) ** 1.4 + .012), .3 + far) for j in range(3)]; q += BEAT * (1 - .03 * i)
look = hup3 + BEAT + 3 * BAR                             # this is where he ought to land. The band is ready
tada(look + BEAT, .55); tada(look + 2 * BEAT, .30); above = look + 2 * BEAT + 1.35
box = lambda m, d=.9: sum(g * np.sin(2 * np.pi * hz(m) * f * T(d)) * np.exp(-T(d) * e) for f, g, e in ((1, 1, 4.5), (2, .35, 7), (4.02, .18, 12)))
for k, (ch, tune) in enumerate((("G", (2, 3, 4)), ("C", (5, 4, 3)), ("G", (2, 1, 0)))):                                        # from very far above: the same waltz, going on, and on
    v = .62 ** k; put(sky, box(deg(0) + 12 - (0, 7, 0)[k]), above + k * BAR, 0, .035 * v, .5)
    for p, d in enumerate(tune): put(sky, box(deg(d) + 12), above + (k * 3 + p) * BEAT, .1, .075 * v, .5)
    for p in (1, 2): [put(sky, box(m + 12, .3), above + (k * 3 + p) * BEAT, -.2, .014 * v, .5) for m in CH[ch][1]]
falls = above + 3 * BAR + .35; put(hook, real('metal-drop', 0, .75, 1.9, 200, 9000), falls, .25, .55, .35); N = int((falls + 2.6) * SR)
b, h = mix(beat, N, .6, 7), mix(hook, N, .6, 7) + mix(sky, N, 2.2, 2.2, 400, 7000)
t = finish(arg.out, b, h, dict(shouts=START, answers=ANS, landings=[ANS[s] + (LEN[s] - 1) * BAR for s in range(S - 1)], third_jump=hup3, look_up=look, above=above, skate=falls), dict(stop=hup3, late_cuckoo=above, last_word=falls), 2.2); (H / "skates-times.json").write_text(json.dumps(t))
