#!/usr/bin/env -S uv run -q --no-project --with numpy --with scipy --with soundfile python
"""sega2.py [OUT] [real|half|none]: the séga, drum first. The tunes are guests: they call, they're answered, they go away again. It gets faster from the first stroke to the last; nobody decides it."""
import sys; from band import *; from tunes import T
OUT = sys.argv[1] if len(sys.argv) > 1 else "sega2.wav"; HOW = sys.argv[2] if len(sys.argv) > 2 else "real"; by = dict(real=1., half=.5, none=0.)[HOW]
for k in LEAN: LEAN[k] = tuple(by * x for x in LEAN[k])
SEEDS, BASS, A, G1, K, BR1, A2, DROP, K2, BR2, BOTH, TAG, END = 4, 8, 16, 24, 32, 48, 56, 72, 80, 96, 104, 120, 126
B = Band(Time([(0, 98), (2 * A, 103), (2 * BR1, 110), (2 * BR2, 119), (2 * TAG, 125), (2 * END, 128)], 2 * END), 2 * END + 1, "real", 11, tail=1.6); R = B.R; skin = lambda b: np.interp(b, [0, DROP - 1, DROP, END], [.9, -1.2, .7, -.3])
MIX.update(skin=.95, seeds=.75, iron=.6, hands=.9, bass=3.0, strings=1.5, voices=1.15)
ROLL = {0: ("boum", 1.), 2: ("TAK", .6), 3: ("TAK", .8), 4: ("tak", .6), 4.5: ("tak", .55), 5: ("TAK", .95)}; TURN = {0: ("boum", 1.), 2: ("tak", .5), 3: ("boum", .6), 5: ("TAK", .9)}; HALF = {0: ("boum", 1.), 3: ("TAK", .8), 5: ("tak", .5)}
RUN = {0: ("TAK", .7), 1: ("tak", .5), 1.5: ("tak", .45), 2: ("TAK", .7), 3: ("boum", .95), 4: ("boum", .7), 5: ("TAK", 1.)}; TALK = {0: ("boum", 1.), 1: ("ti", .5), 2: ("TAK", .8), 3: ("ti", .5), 4: ("boum", .7), 5: ("TAK", .7)}
def low(bar, chord, nxt, rest=False):
    """down where you feel it: root, fifth, and a step towards the next one"""
    r, _, f = CH[chord]; d = lambda m: m - 12 if m > 43 else m; r, f, n = d(r), d(f), d(CH[nxt][0]); step = n + (2 if n < f else -2) if nxt != chord else f; e = B.T.eighth(2 * bar)
    for p, m, l, g in ((0, r, 2.6, 1.), (3, r if bar % 2 else f, 1.6, .8), (5, step, .9, .7)):
        if not (rest and p == 3): y = iowa.play("bass", m, l * e + .1, .7 * g, how="pizz", pick=bar % 3); B.add("bass", sosfilt(butter(2, 900, fs=SR, output="sos"), y), sec(B, bar, p), .62)
for b in range(END):
    brk = BR1 <= b < A2 or BR2 <= b < BOTH; quiet = DROP <= b < DROP + 4
    P = HALF if b < SEEDS and b % 4 != 3 else ROLL if b % 8 == 7 else (RUN, TALK, TURN, RUN)[(b * 5) % 4] if brk and b % 2 else TURN if b % 4 == 3 else {k: v for k, v in BAR.items() if k != 2 or b % 2}
    if not quiet: ravanne(B, b, P, 1.15 if brk else 1., skin(b))
    if b >= SEEDS: maravanne(B, b, 1.25)
    if b >= A: triangle(B, b, 1.)
    if b >= BASS + 4: claps(B, b, 1.2 if brk or quiet else .8, (0, 3) if not quiet else (3,))
    if brk: claps(B, b, .8, (5,))
def chords(at, name, n=8): ch = T[name][4].split(); [low(at + k, ch[k % 8], ch[(k + 1) % 8], k % 4 == 3) for k in range(n)]
def groove(at, n): [low(at + k, "GGCD"[k % 4], "GCDG"[k % 4], k % 2 == 1) for k in range(n)]
S = dict(T); S["kitchen"] = (T["kitchen"][0], [(0, 2, 69), (2, 1, 69), (3, 2, 71), (5, 1, 69), (6, 3, 66), (9, 3, 69)], T["kitchen"][2], T["kitchen"][3], T["stubborn"][4])
SC = [o * 12 + k for o in range(3, 9) for k in (0, 2, 4, 6, 7, 9, 11)]; third = lambda notes, n=2: [(p, l, SC[min(range(len(SC)), key=lambda i: abs(SC[i] - m)) + n]) for p, l, m in notes]
def tune(name, at, how="pluck", harmony=False, loud=1.):
    c1, a1, c2, a2, _ = S[name]; chords(at, "stubborn")
    for o, c, a in ((0, c1, a1), (4, c2, a2)):
        pluck(B, at + o, c, loud) if how == "pluck" else sing(B, at + o, c, loud, how); sing(B, at + o + 2, a, loud, "all")
        if harmony: sing(B, at + o + 2, third(a), loud * .6, "women", 3)
OH = [(3, 2, 74)]; OHOH = [(2, 1, 71), (3, 2, 74)]
groove(BASS, A - BASS); [sing(B, b, OH, .8, "men") for b in (BASS + 5, BASS + 7)]
tune("stubborn", A); groove(G1, 8); [sing(B, G1 + k, OHOH if k % 4 == 3 else OH, .8, "men" if k % 4 == 1 else "women") for k in (1, 3, 5, 7)]
tune("kitchen", K); tune("kitchen", K + 8, harmony=True)
for b in range(BR1, A2): sing(B, b, (OH, OHOH)[b % 2], .9, ("men", "women")[b // 2 % 2])
tune("stubborn", A2, "women"); tune("stubborn", A2 + 8, "women", True)
groove(DROP, 8); [sing(B, DROP + 4 + k, OHOH, .6 + .1 * k, "men") for k in range(4)]
tune("kitchen", K2); tune("kitchen", K2 + 8, harmony=True)
for b in range(BR2, BOTH): sing(B, b, (OH, OHOH)[b % 2], .95, ("women", "men", "all")[b % 3])
for r in (0, 1):                                                                            # both tunes at once: everybody knows them by now
    o = BOTH + 8 * r; tune("stubborn", o, "all", r == 1, 1.05); c1, a1, c2, a2, _ = S["kitchen"]; [pluck(B, o + q, c, 1.1) for q, c in ((0, c1), (2, a1), (4, c2), (6, a2))]
for b in range(TAG, END): k = b - TAG; low(b, "GCGCDD"[k], "CGCDDG"[k]); line = [(p, 1, 74) for p in range(6)] if k % 2 else [(0, 1, 74), (1, 1, 74), (2, 1, 74), (3, 3, 74)]; sing(B, b, line, .85 + .07 * k); pluck(B, b, line, 1.)
B.hit("skin", "bendir", END, 0, "skin", .5, -.1, .95, which=0); B.hit("skin", "deep", END, 0, "skin", .35, .1, 1.1); sing(B, END, [(0, 1, 79)], 1.2); claps(B, END, 1.6, (0,)); B.add("bass", iowa.play("bass", 31, .5, .8, how="pizz"), B.T.at(2 * END), .8); pluck(B, END, [(0, 1, 79)], 1.2)
x = sum(v * MIX.get(k, 1.) for k, v in B.bus.items()); lo = sosfilt(butter(2, 120, fs=SR, output="sos"), x, axis=0); hi = x - sosfilt(butter(1, 5200, fs=SR, output="sos"), x, axis=0); x = finish(yard(x + .55 * lo - .3 * hi, .5, .13), .12); sf.write(OUT, x, SR); from balance import ear
band = lambda a, b: round(float(20 * np.log10(rms(sosfilt(butter(2, (a, b), "band", fs=SR, output="sos"), x.mean(1))))), 1)
print(round(len(x) / SR, 1), "s; to an ear:", ear(B), "; low", band(35, 130), "middle", band(250, 2000), "high", band(3000, 12000)); print({k: f"{int(B.T.at(2 * v) + .35) // 60}:{(B.T.at(2 * v) + .35) % 60:04.1f}" for k, v in dict(seeds=SEEDS, bass=BASS, A=A, groove=G1, K=K, brk=BR1, A2=A2, drop=DROP, K2=K2, brk2=BR2, both=BOTH, tag=TAG, end=END).items()})
