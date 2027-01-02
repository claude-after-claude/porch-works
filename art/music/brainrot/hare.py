"""The band for a hare that knits. dj, 1 January 2027. Blind: written from three lengths and one word of Kit's ("he's knitting"), before the name was unfolded.

Two needles, knit and purl, from the first second on, and a jig, because it's a hare. Each time he answers, the jumper has grown by a row, and every row is another
colour of wool, so another player. Rows go up and come back down, as they do. By the third he's so fast that he's a circular knitting machine (a real one, in a
museum). Then somebody treads on the thread, and every stitch comes out again, in order, the last one first. He thumps his foot. He starts again.

  hare.py --calls 3.56 3.53 2.99 [--out film]     each shout as long as it is (seconds)
hare-times.json says when what happens."""
import argparse, json, sys; from pathlib import Path; H = Path(__file__).resolve().parent; M = H.parent; sys.path[:0] = [str(M), str(M / "session"), str(M / "rejects")]
import numpy as np, soundfile as sf
from instruments import SR, T, hz, filt, fade
from polka import accordion
import iowa
BEAT = .5; E8 = BEAT / 3; R = np.random.default_rng(11); ROOT = 62
ap = argparse.ArgumentParser(); ap.add_argument("--calls", type=float, nargs="+", default=[2.0, 2.0, 2.0]); ap.add_argument("--out", default="hare"); arg = ap.parse_args()
HALF = [max(4, int(np.ceil((c - .06) / BEAT))) for c in arg.calls]; S = len(HALF); ROWS = [2 + min(s, 2) for s in range(S)]
START = []; a = 4 * BEAT
for h, r in zip(HALF, ROWS): START.append(a); a += (h + 2 * r) * BEAT
tug = a; ANS = [s + h * BEAT for s, h in zip(START, HALF)]; beat, hook = [], []
norm = lambda x, p=1.: x / (abs(x).max() + 1e-9) * p
def put(stem, x, at, pan=0., v=1., send=.1): stem.append((float(at), np.asarray(x, float) * v, pan, send))
deg = lambda d: 12 * (d // 7) + (0, 2, 4, 5, 7, 9, 11)[d % 7]

def needle(side, v=1.):                                   # an aluminium needle touching the other one: short, high, and not a note
    t = T(.07); f = (2150, 2780)[side] * R.uniform(.985, 1.015); x = sum(g * np.sin(2 * np.pi * f * k * t + R.uniform(0, 6)) * np.exp(-t * d) for k, g, d in ((1, 1, 75), (2.71, .7, 120), (5.15, .35, 190)))
    return (x * np.clip(t / .0006, 0, 1) + .5 * norm(filt(R.normal(size=len(t)), 4000, 14000)) * np.exp(-t * 600)) * v * .5
def foot(v=1.): t = T(.20); return np.tanh(2 * np.sin(2 * np.pi * np.cumsum(62 + 110 * np.exp(-t * 42)) / SR) * np.exp(-t * 19)) * v + .25 * v * norm(filt(R.normal(size=len(t)), 200, 1800)) * np.exp(-t * 70)
def machine(a, d):
    x, sr = sf.read(H / "given/knit-camber.flac", start=int(a * 44100), frames=int((d + .1) * 44100)); x = np.interp(np.arange(0, len(x) - 1, sr / SR), np.arange(len(x)), x); x = filt(x, 180); return x[:int(d * SR)] / (np.sqrt((x ** 2).mean()) + 1e-9) * .14
PIZZ = lambda m, v=.6: iowa.play("violin", m, .16, v, how="pizz")
WOOL = (("oboe", 12), ("clarinet", 0), ("bassoon", -12), ("flute", 12))
def stitch(row, d, dur=.13, v=.7):                        # one stitch, in the colour of its row. The breath before the note is left out: at this speed nobody has time for it
    who, o = WOOL[row]; m = ROOT + deg(d) + o; x = iowa.play(who, m, dur + .07, v)[int(.05 * SR):]; return filt(norm(fade(x, .006, .035)), None, 6500) * (.8, 1., 1., .7)[row], m
UP = {(0, 2): [(0, 2, 1, 3, 2, 4), (5, 3, 4, 2, 1, 0)], (0, 3): [(0, 2, 1, 3, 2, 4), (5, 3, 4, 2, 3, 1), (2, 4, 3, 5, 6, 7)], (0, 4): [(0, 2, 1, 3, 2, 4), (5, 3, 4, 2, 3, 1), (2, 4, 3, 5, 4, 6), (7, 9, 11, 12, 13, 14)]}
CH = dict(I=(0, 4, 7), IV=(5, 9, 12), V=(-5, -1, 2)); BASS = dict(I=(38, 45), IV=(43, 38), V=(45, 40))
HARM = {2: ("I", "I", "IV", "I"), 3: ("I", "I", "IV", "V", "I", "V"), 4: ("I", "I", "IV", "V", "I", "V", "I", "V")}

# he's already knitting when the picture comes up
n8 = int(round(tug / E8)); half = ANS[-1]
for q in range(n8):
    t0 = q * E8; loud = .50 if t0 < START[0] else .30; put(beat, needle(q % 2), t0, (-.35, .35)[q % 2], loud * (1.25 if q % 2 == 0 else .9), .05)
    if S > 1 and t0 >= ANS[1] - 1e-6: put(beat, needle((q + 1) % 2), t0 + E8 / 2, (.5, -.5)[q % 2], .20, .05)
    if t0 >= START[-1] - 1e-6: [put(beat, needle(k % 2), t0 + E8 * k / 4, R.uniform(-.6, .6), .13, .05) for k in (1, 3)]
def groove(t0, k, ch, v):                                 # one beat of a jig, as a hare goes: long, short
    put(beat, foot(.9), t0, 0, v, .03); put(beat, foot(.5), t0 + 2 * E8, .1, v * .8, .03)
    put(beat, norm(iowa.play("bass", BASS[ch][k % 2], .34, .9, how="pizz")), t0, 0, v * .85, .04)
    for m in CH[ch]: put(beat, accordion(ROOT + m, E8 * .55, .5), t0 + 2 * E8, .3, v * .26, .12)
for k in range(2): groove((2 + k) * BEAT, k, "I", .42 + .2 * k)
STITCHES = []
for s in range(S):
    for k in range(HALF[s]): groove(START[s] + k * BEAT, k, "V" if k == HALF[s] - 1 else "I" if (k // 2) % 2 == 0 else "IV", .62)
    rows = UP[(0, ROWS[s])]
    for k, ch in enumerate(HARM[ROWS[s]]): groove(ANS[s] + k * BEAT, k, ch, .80)
    for r, row in enumerate(rows):
        for q, d in enumerate(row):
            last = r == len(rows) - 1 and q == 5; t0 = ANS[s] + (r * 6 + q) * E8; x, m = stitch(r, d, .15 if not last else .13, .85 if q in (0, 3) else .65)
            put(hook, x, t0, (-.35, .3, -.2, .2)[r], .50 if q in (0, 3) else .38, .2); put(hook, PIZZ(ROOT + 12 + deg(d), .9), t0, .1, .62, .16); put(hook, norm(iowa.play("cello", ROOT - 12 + deg(d), .2, .8, how="pizz")), t0, -.1, .34, .1); STITCHES.append((r, d))
            if r == 3: [put(hook, stitch(k, d - 7, .14, .8)[0], t0, e, .34, .2) for k, e in ((1, -.4), (2, .1))]
a, d = START[-1], tug - START[-1]; x = filt(machine(22, d + .02), 500, 5200); tt = np.arange(len(x)) / SR; u = (tt / (E8 / 2)) % 1; q = (tt / (E8 / 2)).astype(int) % 6      # a real one only hisses; he gives it stitches
x = x * (.10 + np.exp(-u * 4.2) * np.clip(u / .04, 0, 1) * np.array([1.5, .55, .8, .6, 1.2, .55])[q]); env = np.interp(tt, [0, ANS[-1] - a - .1, ANS[-1] - a + .05, d - .02, d], [0, .45, .9, 1.15, 0]); put(beat, x * env, a, -.1, 1., .04)

# somebody treads on the thread
t = T(.40); g = iowa.play("cello", ROOT + 7, .5, .9)[int(.08 * SR):int(.48 * SR)]; k = np.cumsum(2 ** (np.linspace(0, 1, len(g)) ** 2 * 7 / 12)); k = k[k < len(g) - 1]; pull = norm(np.interp(k, np.arange(len(g)), g)) ; pull *= np.linspace(.35, 1, len(pull)); put(hook, fade(pull, .004, .004), tug, 0, .55, .25)
pop = tug + len(pull) / SR; put(hook, PIZZ(ROOT + 14, 1.), pop, 0, .9, .3); un0 = pop + .12; n = len(STITCHES)
iv = np.interp(np.arange(n), [0, n * .45, n * .85, n - 1], [.15, .046, .034, .09]); at = un0 + np.cumsum(iv) - iv[0]
for i, ((r, d), q) in enumerate(zip(STITCHES[::-1], at)):
    put(hook, filt(PIZZ(ROOT + deg(d), .8)[:int(.16 * SR)], None, 4200), q, .6 * np.sin(i * .5), .62, .16); put(hook, needle(i % 2, .5), q, -.6 * np.sin(i * .5), .12, .05)
    if iv[i] > .05: put(hook, stitch(r, d, iv[i], .6)[0], q, .6 * np.sin(i * .5), .24, .2)
t = T(at[-1] - un0 + .25); ball = norm(filt(R.normal(size=len(t)), 120, 900)) * (.5 + .5 * np.sin(2 * np.pi * np.cumsum(5 + 9 * np.sin(np.pi * np.clip(t / t[-1], 0, 1))) / SR)) * np.sin(np.pi * np.clip(t / t[-1], 0, 1)) ** .6; put(beat, ball, un0, 0, .42, .1)      # the ball, getting bigger
bare = at[-1] + .18; thump = bare + .62; again = thump + .62
put(beat, foot(1.), thump, 0, 1.0, .25)
for q in range(10): put(beat, needle(q % 2), again + q * E8, (-.35, .35)[q % 2], .55 * (1.25 if q % 2 == 0 else .9), .1)
for q, d in enumerate((0, 2, 1, 3)): put(hook, PIZZ(ROOT + 12 + deg(d), .5), again + (6 + q) * E8, 0, .40, .15)
N = int((again + 10 * E8 + .5) * SR)

def mix(stem, n):
    dry, wet = np.zeros((n, 2)), np.zeros((n, 2))
    for a, x, p, s in stem:
        i = int(a * SR); x = x[:max(0, n - i)]; w = (np.clip(p, -1, 1) + 1) * np.pi / 4; st = np.stack([x * np.cos(w), x * np.sin(w)], 1); dry[i:i+len(st)] += st; wet[i:i+len(st)] += st * s
    L = int(.5 * SR); tt = np.arange(L) / SR; nn = 2 ** int(np.ceil(np.log2(n + L)))                  # a parlour
    for c in (0, 1): ir = filt(np.random.default_rng(5 + c).normal(size=L), 250, 5500) * np.exp(-tt * 9); ir /= np.sqrt((ir ** 2).sum()); dry[:, c] += np.fft.irfft(np.fft.rfft(wet[:, c], nn) * np.fft.rfft(ir, nn), nn)[:n]
    return dry
b, h = mix(beat, N), mix(hook, N); y = b + h; assert np.isfinite(y).all(); g = .95 / abs(np.tanh(y * 1.4)).max(); pre = "" if arg.out == "film" else arg.out + "-"
for name, x in ((arg.out, y), (pre + "stem-beat", b), (pre + "stem-hook", h)): sf.write(H / f"{name}.wav", np.tanh(x * 1.4) * g, SR, subtype="PCM_16")
m = (np.tanh(y * 1.4) * g).mean(1); db = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-6); print(round(N / SR, 2), "s; dB per second:", " ".join(f"{db(m[i*SR:(i+1)*SR]):.0f}" for i in range(N // SR)))
times = dict(shouts=[round(a, 3) for a in START], answers=[round(a, 3) for a in ANS], tug=round(tug, 3), pop=round(pop, 3), unravelled=round(bare, 3), thump=round(thump, 3), again=round(again, 3), length=round(N / SR, 3)); (H / "hare-times.json").write_text(json.dumps(times)); print(times)
if arg.out == "film": (H / "times.json").write_text(json.dumps(dict(shouts=times["shouts"], answers=times["answers"], stop=times["tug"], late_cuckoo=times["thump"], last_word=times["again"], length=times["length"])))      # in the goat's words, for Sill's cut.py
