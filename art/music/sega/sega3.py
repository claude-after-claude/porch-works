#!/usr/bin/env -S uv run -q --no-project --with numpy --with scipy --with soundfile python
"""sega3.py [OUT]: the séga, third version. A fourth lower, a darker skin, one fill in eight bars, and it dares to go quiet: once with only seeds and hands, once with hardly anything. Then the men alone, in the minor, on a slack drum; then somebody holds the skin to the fire."""
import sys; from band import *; from tunes import T
OUT = sys.argv[1] if len(sys.argv) > 1 else "sega3.wav"; K = -5
SEEDS, BASS, A, G1, KI, HUSH, BR, A2, K2, DROP, MEN, WOMEN, FIRE, A3, BOTH, TAG, END = 4, 8, 16, 24, 28, 36, 40, 46, 54, 62, 65, 73, 81, 85, 93, 101, 106
B = Band(Time([(0, 98), (2 * A, 103), (2 * BR, 109), (2 * DROP, 114), (2 * FIRE, 117), (2 * TAG, 125), (2 * END, 127)], 2 * END + 6), 2 * END + 1, "real", 11, tail=5.); R = B.R
skin = lambda b: np.interp(b, [0, FIRE - 1, FIRE, END], [.9, -1.5, .8, -.1]); MIX.update(skin=1.0, seeds=.72, iron=.5, hands=.9, bass=3.0, strings=1.5, voices=1.2)
low_ = lambda m: m - 12 if m > 43 else m; CK = {k: tuple(low_(m + K) for m in v) for k, v in CH.items()}
TURN = {0: ("boum", 1.), 2: ("tak", .5), 3: ("boum", .6), 5: ("TAK", .9)}; HALF = {0: ("boum", 1.), 3: ("TAK", .7), 5: ("tak", .4)}; HEART = {0: ("boum", .9), 2: ("ti", .3), 5: ("ti", .5)}; TALK = {0: ("boum", 1.), 1: ("ti", .5), 2: ("TAK", .8), 3: ("ti", .5), 4: ("boum", .7), 5: ("TAK", .7)}
def drum(b, P, loud=1., warm=0., pan=-.15):
    """the ravanne, darker: skin first, edge second"""
    f = 2 ** (warm / 12)
    for p, (k, g) in P.items():
        if k == "boum": B.hit("skin", "bendir", b, p, "skin", .27 * g * loud, pan, .9 * f, which=0); B.hit("skin", "deep", b, p, "skin", .17 * g * loud, pan, 1.08 * f); B.hit("skin", "ti", b, p, "skin", .04 * g * loud, pan, .75 * f)
        elif k == "TAK": B.hit("skin", "tak", b, p, "skin", .40 * g * loud, pan, .55 * f, bright=2600); B.hit("skin", "bendir", b, p, "skin", .19 * g * loud, pan, 1.1 * f, which=2)
        elif k == "tak": B.hit("skin", "tak", b, p, "skin", .42 * g * loud, pan, .6 * f, bright=2000); B.hit("skin", "bendir", b, p, "skin", .14 * g * loud, pan, 1. * f, which=2)
        elif R.random() < .65: B.hit("skin", "ti", b, p, "skin", .36 * g * loud, pan, .72 * f)
for b in range(END):
    hush = HUSH <= b < BR; drop = DROP <= b < MEN; men = MEN <= b < MEN + 8; brk = BR <= b < A2
    if not hush and not drop: drum(b, HALF if b < SEEDS else HEART if men and b < MEN + 4 else HALF if men else TALK if brk and b % 2 else TURN if b % 8 == 7 else {k: v for k, v in BAR.items() if k != 2 or b % 2}, 1.1 if brk else 1., skin(b))
    if b >= SEEDS: maravanne(B, b, .35 if drop else .7 if men else .8 if hush else 1.2)
    if A <= b and not hush and not drop and not men: triangle(B, b, 1.)
    if b >= BASS + 4 and not drop and not men: claps(B, b, 1.1 if hush or brk else .8, (3,) if hush or b % 2 else (0, 3))
def low(b, chord, nxt, rest=False, long=False):
    r, _, f = CK[chord]; n = CK[nxt][0]; step = n + (2 if n < f else -2) if nxt != chord else f; e = B.T.eighth(2 * b)
    for p, m, l, g in ((0, r, 5. if long else 2.6, 1.), (3, r if b % 2 else f, 1.6, .8), (5, step, .9, .7)):
        if not (rest and p == 3) and not (long and p): y = iowa.play("bass", m, l * e + .1, .7 * g, how="pizz", pick=b % 3); B.add("bass", sosfilt(butter(2, 900, fs=SR, output="sos"), y), sec(B, b, p), .62)
def groove(at, n): [low(at + k, "GGCD"[k % 4], "GCDG"[k % 4], k % 2 == 1) for k in range(n)]
up = lambda notes: [(p, l, m + K) for p, l, m in notes]; S = {k: (*map(up, v[:4]), v[4].split()) for k, v in T.items()}; S["kitchen"] = (S["kitchen"][0], up([(0, 2, 69), (2, 1, 69), (3, 2, 71), (5, 1, 69), (6, 3, 66), (9, 3, 69)]), *S["kitchen"][2:4], S["stubborn"][4])
SC = [o * 12 + (k + K) % 12 for o in range(3, 9) for k in (0, 2, 4, 6, 7, 9, 11)]; SC.sort(); third = lambda notes, n=2: [(p, l, SC[min(range(len(SC)), key=lambda i: abs(SC[i] - m)) + n]) for p, l, m in notes]
def voice(b, notes, gain=1., who="all", people=5): sing(B, b, notes, gain, who, people, slide=.55)
def chords(at, ch, n=8, rest=True): [low(at + k, ch[k % 8], ch[(k + 1) % 8], rest and k % 4 == 3) for k in range(n)]
def tune(name, at, call="pluck", ans="all", harmony=False, loud=1.):
    c1, a1, c2, a2, ch = S[name]; chords(at, ch)
    for o, c, a in ((0, c1, a1), (4, c2, a2)):
        pluck(B, at + o, c, loud) if call == "pluck" else voice(at + o, c, loud, call); voice(at + o + 2, a, loud, ans)
        if harmony: voice(at + o + 2, third(a), loud * .5, "women", 3)
OH = up([(3, 2, 74)]); OHOH = up([(2, 1, 71), (3, 2, 74)])
groove(BASS, A - BASS); [voice(b, OH, .8, "men") for b in (BASS + 5, BASS + 7)]
tune("stubborn", A, ans="women"); groove(G1, 4); voice(G1 + 1, OH, .8, "men"); voice(G1 + 3, OHOH, .9, "men")
tune("kitchen", KI)
[voice(HUSH + k, (OH, OHOH)[k % 2], .6, "men", 3) for k in range(4)]                         # seeds, one clap, three men
groove(BR, A2 - BR); [voice(b, (OH, OHOH)[b % 2], .9, ("men", "women")[b // 2 % 2]) for b in range(BR, A2)]
tune("stubborn", A2, "women", "men"); tune("kitchen", K2, harmony=True)
c1, a1, c2, a2, ch = S["minor"]                                                              # after three bars of hardly anything
for o, line in ((0, c1), (2, a1), (4, c2), (6, a2)): voice(MEN + o, line, 1., "men", 2 + o // 2)
for k in range(4, 8): low(MEN + k, ch[k], ch[(k + 1) % 8], long=True)
chords(WOMEN, ch); [voice(WOMEN + o, line, 1., w) for o, line, w in ((0, c1, "men"), (2, a1, "women"), (4, c2, "men"), (6, a2, "women"))]
groove(FIRE, 4); voice(FIRE + 1, OH, .8, "women"); voice(FIRE + 3, OHOH, 1., "all")
tune("stubborn", A3, harmony=True)
tune("stubborn", BOTH, "women", "women", loud=1.05); c1, a1, c2, a2, _ = S["kitchen"]; [pluck(B, BOTH + q, c, 1.1) for q, c in ((0, c1), (2, a1), (4, c2), (6, a2))]
for b in range(TAG, END): k = b - TAG; low(b, "GCGCD"[k], "CGCDG"[k]); line = up([(p, 1, 74) for p in range(6)] if k % 2 else [(0, 1, 74), (1, 1, 74), (2, 1, 74), (3, 3, 74)]); voice(b, line, .85 + .06 * k)
drum(END, {0: ("boum", 1.25)}, 1., skin(END)); claps(B, END, 1.5, (0,)); B.hit("iron", "ting", END, 0, "iron", .05, .1, 1.04, which=3); B.add("bass", iowa.play("bass", 38, 3.6, .8, how="pizz"), B.T.at(2 * END), .7); pluck(B, END, [(0, 9, 62)], 1.1); pluck(B, END, [(0, 9, 69)], .9, low=False)
keep, B.bus = B.bus, {}; sing(B, END, [(0, 18, 69)], 1.1, "all", 5, .5); sing(B, END, [(0, 18, 66)], .7, "all", 3, .5); sing(B, END, [(0, 18, 74)], .6, "women", 2, .5); v = B.bus["voices"]; B.bus = keep; t = np.arange(len(v)) / SR - B.start - B.T.at(2 * END); B.bus["voices"] += v * (np.exp(-np.maximum(0, t) / 1.15) * np.clip((2.75 - t) / .6, 0, 1))[:, None]   # everybody lets go by themselves
x = sum(v * MIX.get(k, 1.) for k, v in B.bus.items()); lo = sosfilt(butter(2, 120, fs=SR, output="sos"), x, axis=0); hi = x - sosfilt(butter(1, 5200, fs=SR, output="sos"), x, axis=0); x = finish(yard(x + .5 * lo - .35 * hi, .5, .13), .12); sf.write(OUT, x, SR); from balance import ear
band = lambda a, b: round(float(20 * np.log10(rms(sosfilt(butter(2, (a, b), "band", fs=SR, output="sos"), x.mean(1))))), 1); at = lambda b: B.T.at(2 * b) + B.start; lev = lambda a, b: round(float(20 * np.log10(rms(x[int(at(a) * SR):int(at(b) * SR)]))), 1)
print(round(len(x) / SR, 1), "s; to an ear:", ear(B), "; low", band(35, 130), "middle", band(250, 2000), "high", band(3000, 12000))
M = dict(seeds=(SEEDS, BASS), bass=(BASS, A), A=(A, G1), K=(KI, HUSH), hush=(HUSH, BR), talk=(BR, A2), A2=(A2, K2), K2=(K2, DROP), drop=(DROP, MEN), men=(MEN, WOMEN), women=(WOMEN, FIRE), fire=(FIRE, A3), A3=(A3, BOTH), both=(BOTH, TAG), tag=(TAG, END)); print("  ".join(f"{k} {int(at(a) // 60)}:{at(a) % 60:04.1f} ({lev(a, b)} dB)" for k, (a, b) in M.items()), f" end {int(at(END) // 60)}:{at(END) % 60:04.1f}")
