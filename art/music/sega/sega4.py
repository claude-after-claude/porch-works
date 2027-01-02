#!/usr/bin/env -S uv run -q --no-project --with numpy --with scipy --with soundfile python
"""sega4.py [OUT]: the séga, tune first. An accordion made of two mouth organs, a tenor saxophone, a trumpet, and the same measured drums as a floor under them. It starts with the tune and keeps coming back to it. In D."""
import sys; from reeds import *; from tunes import T; from balance import ear
OUT = sys.argv[1] if len(sys.argv) > 1 else "sega4.wav"; K = -5
K2, VAMP, STUB, K3, HUSH, MIN, MIN2, FIRE, STUB2, BOTH, LAST, TAG, END = 8, 16, 18, 26, 34, 38, 46, 54, 56, 64, 72, 80, 85
B = Band(Time([(0, 102), (2 * K3, 109), (2 * MIN, 111), (2 * FIRE, 116), (2 * LAST, 122), (2 * END, 126)], 2 * END + 6), 2 * END + 1, "real", 11, tail=5.); R = B.R; skin = lambda b: np.interp(b, [0, FIRE - 1, FIRE, END], [.9, -1.5, .8, -.1])
low_ = lambda m: m - 12 if m > 43 else m; CK = {k: tuple(low_(m + K) for m in v) for k, v in CH.items()}; up = lambda notes, k=K: [(p, l, m + k) for p, l, m in notes]; S = {k: (*map(up, v[:4]), v[4].split()) for k, v in T.items()}
S["kitchen"] = (S["kitchen"][0], up([(0, 2, 69), (2, 1, 69), (3, 2, 71), (5, 1, 69), (6, 3, 66), (9, 3, 69)]), *S["kitchen"][2:4], S["stubborn"][4]); SC = sorted(o * 12 + (k + K) % 12 for o in range(3, 9) for k in (0, 2, 4, 6, 7, 9, 11)); third = lambda notes, n=2: [(p, l, SC[min(range(len(SC)), key=lambda i: abs(SC[i] - m)) + n]) for p, l, m in notes]
TURN = {0: ("boum", 1.), 2: ("tak", .5), 3: ("boum", .6), 5: ("TAK", .9)}; HEART = {0: ("boum", 1.), 2: ("ti", .4), 5: ("ti", .6)}
def drum(b, P, loud=1., warm=0., pan=-.15):
    f = 2 ** (warm / 12)
    for p, (k, g) in P.items():
        if k == "boum": B.hit("skin", "bendir", b, p, "skin", .27 * g * loud, pan, .9 * f, which=0); B.hit("skin", "deep", b, p, "skin", .17 * g * loud, pan, 1.08 * f)
        elif k in ("TAK", "tak"): big = k == "TAK"; B.hit("skin", "tak", b, p, "skin", (.34 if big else .36) * g * loud, pan, .55 if big else .6, bright=2400 if big else 1800); B.hit("skin", "bendir", b, p, "skin", (.20 if big else .14) * g * loud, pan, (1.1 if big else 1.) * f, which=2)
        elif R.random() < .65: B.hit("skin", "ti", b, p, "skin", .36 * g * loud, pan, .72 * f)
def low(b, chord, nxt, long=False):
    r, _, f = CK[chord]; n = CK[nxt][0]; step = n + (2 if n < f else -2) if nxt != chord else f; e = B.T.eighth(2 * b)
    for p, m, l, g in ((0, r, 5. if long else 2.6, 1.), (3, r if b % 2 else f, 1.6, .8), (5, step, .9, .7)):
        if not (long and p): y = iowa.play("bass", m, l * e + .1, .7 * g, how="pizz", pick=b % 3); B.add("bass", sosfilt(butter(2, 900, fs=SR, output="sos"), y), sec(B, b, p), .62)
def under(at, ch, n=8, long=False, left=(2, 5), g=1.):
    for k in range(n): c, d = ch[k % len(ch)], ch[(k + 1) % len(ch)]; low(at + k, c, d, long); (squeeze(B, at + k, [m + K for m in CH[c]], left, gain=g) if left else None)
def acc(at, notes, **k): kord(B, at, notes, scale=SC, **k)
def horns(at, notes, who=("sax",), loud="f", g=1.):
    for i, w in enumerate(who): lead(B, w, at, notes if i == 0 else third(notes), loud, gain=g * (1 if i == 0 else .7), pan=(.3, -.35)[i])
def parts(name, at, call, ans): c1, a1, c2, a2, _ = S[name]; [(call(at + o, c), ans(at + o + 2, a)) for o, c, a in ((0, c1, a1), (4, c2, a2))]
kc = S["kitchen"][4]; sc = S["stubborn"][4]; mc = S["minor"][4]; oct8 = lambda notes, k=12: [(p, l, m + k) for p, l, m in notes]
parts("kitchen", 0, acc, acc); under(4, kc[4:], 4, left=None)                                 # 1: the tune, by itself; the drums fall in with its second half
parts("kitchen", K2, lambda b, n: horns(b, n), acc); under(K2, kc)
under(VAMP, "GD", 2, left=(1, 2, 4, 5)); horns(VAMP + 1, up([(3, 1, 74), (5, 1, 74)]), ("trumpet", "sax"))
parts("stubborn", STUB, acc, lambda b, n: horns(b, n, ("sax", "trumpet"))); under(STUB, sc)
parts("kitchen", K3, lambda b, n: (acc(b, n), acc(b, third(n), gain=.55, graces=0)), lambda b, n: (acc(b, n), horns(b, n, ("trumpet",), "mf", .8))); under(K3, kc)
c1, a1, c2, a2, _ = S["kitchen"]; acc(HUSH, oct8(c1, -12), v=.5, gain=1.15); acc(HUSH + 2, oct8(a1, -12), v=.5, gain=1.15)                                  # 2: the same tune, low, seeds and hands
parts("minor", MIN, lambda b, n: horns(b, n, g=1.05), lambda b, n: horns(b, n, g=1.05)); under(MIN, mc, long=True, left=None)                               # 3: the sax alone, in the minor, over a tired drum
parts("minor", MIN2, lambda b, n: (acc(b, n), horns(b, n, g=.7)), lambda b, n: (acc(b, n), acc(b, third(n), gain=.55, graces=0))); under(MIN2, mc)
under(FIRE, "GD", 2, left=(1, 2, 4, 5)); horns(FIRE + 1, up([(3, 1, 74), (5, 1, 74)]), ("trumpet", "sax"))
parts("stubborn", STUB2, lambda b, n: horns(b, n, ("trumpet", "sax")), acc); under(STUB2, sc)
parts("kitchen", BOTH, acc, acc); c1, a1, c2, a2, _ = S["stubborn"]; [horns(BOTH + o, n, g=.6, loud="mf") for o, n in ((0, c1), (2, a1), (4, c2), (6, a2))]; under(BOTH, sc)
parts("kitchen", LAST, lambda b, n: (acc(b, n), horns(b, n, ("trumpet", "sax"), g=.85)), lambda b, n: (acc(b, n), acc(b, third(n), gain=.6, graces=0), horns(b, n, g=.7))); under(LAST, kc)
c1, a1, c2, a2, _ = S["kitchen"]                                                              # 4: the last phrase again, because nobody wants to stop, and once more
for o in (0, 2): acc(TAG + o, a2[:-1] + [(6, 3, a2[-1][2]), (9, 3, a2[-1][2])] if o == 0 else a2); horns(TAG + o, a2, ("trumpet", "sax"), g=.85)
under(TAG, "DGDGG", 5); acc(TAG + 4, up([(0, 1, 79), (2, 1, 79), (3, 2, 79)])); horns(TAG + 4, up([(0, 1, 79), (2, 1, 79), (3, 2, 79)], K - 12), ("sax",), "ff")
for b in range(4, END):
    hush = HUSH <= b < MIN; tired = MIN <= b < MIN2
    if not hush: drum(b, HEART if tired else TURN if b in (VAMP + 1, FIRE + 1, LAST - 1, K3 - 1) else {k: v for k, v in BAR.items() if k != 2 or b % 2}, 1., skin(b))
    maravanne(B, b, 1.3 if hush else 1.)
    if b >= K2 and not hush and not tired: triangle(B, b, 1.)
for b in range(2, END): claps(B, b, 1., (0, 3) if b < 4 or b >= LAST or HUSH <= b < MIN else (3,)) if not MIN <= b < MIN2 else None
drum(END, {0: ("boum", 1.2)}, 1., skin(END)); claps(B, END, 1.5, (0,)); B.add("bass", iowa.play("bass", 38, 3.4, .8, how="pizz"), B.T.at(2 * END), .7); tend = B.T.at(2 * END)
n = int(3.2 * SR); t = np.arange(n) / SR; air = np.interp(t, [0, .05, .4, 2.2, 3.2], [1.1, 1, .8, .3, 0])
for m, g in ((50, .6), (57, .6), (62, 1.), (66, .8), (69, .9), (74, .9)): B.add("kord", jam.bend(reed(m, 3.15, .7)[:n], -25 * np.clip((t - 1.6) / 1.5, 0, 1) ** 2)[:n] * air[:len(t)], tend, .062, -.08)     # the bellows run out
# the desk: how loud each is to an ear, against the accordion
for k in list(B.bus): MIX[k] = 1.
want = dict(kord=0, sax=-.5, trumpet=-3, skin=-5, chank=-11, bass=-16, hands=-13, seeds=-19, iron=-25); have = ear(B); MIX.update({k: 10 ** ((want[k] - have[k]) / 20) for k in want if k in have}); print("as it came:", have)
x = sum(v * MIX[k] for k, v in B.bus.items()); lo = sosfilt(butter(2, 120, fs=SR, output="sos"), x, axis=0); hi = x - sosfilt(butter(1, 7000, fs=SR, output="sos"), x, axis=0); x = finish(yard(x + .5 * lo - .25 * hi, .5, .13), .12); sf.write(OUT, x, SR)
at = lambda b: B.T.at(2 * b) + B.start; lev = lambda a, b: round(float(20 * np.log10(rms(x[int(at(a) * SR):int(at(b) * SR)]))), 1); band = lambda a, b: round(float(20 * np.log10(rms(sosfilt(butter(2, (a, b), "band", fs=SR, output="sos"), x.mean(1))))), 1)
P = [("tune", 0), ("drums in", 4), ("sax calls", K2), ("vamp", VAMP), ("stubborn", STUB), ("tune 3", K3), ("hush", HUSH), ("minor sax", MIN), ("minor 2", MIN2), ("fire", FIRE), ("stubborn 2", STUB2), ("both", BOTH), ("last", LAST), ("tag", TAG), ("end", END)]
print(round(len(x) / SR, 1), "s", ear(B), "low", band(35, 130), "middle", band(250, 2000), "high", band(3000, 12000)); print("  ".join(f"{k} {int(at(a) // 60)}:{at(a) % 60:04.1f} ({lev(a, b)})" for (k, a), (_, b) in zip(P, P[1:])), f"end {int(at(END) // 60)}:{at(END) % 60:04.1f}")
