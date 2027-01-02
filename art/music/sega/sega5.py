#!/usr/bin/env -S uv run -q --no-project --with numpy --with scipy --with soundfile python
"""sega5.py [OUT]: the séga that sways. The tune goes in twos across the drum's threes. An accordion made of two mouth organs, plucked strings, a tenor saxophone that gets a solo, a trumpet, the measured drums, and a yard with people in it. In D."""
import sys; from reeds import *; from tunes import T; from balance import ear
OUT = sys.argv[1] if len(sys.argv) > 1 else "sega5.wav"; K = -5
K2, STUB, K3, HUSH, MIN, MIN2, FIRE, SOLO, LAST, TAG, END = 8, 16, 24, 32, 36, 44, 48, 48, 56, 64, 66
B = Band(Time([(0, 95), (2 * K3, 101), (2 * MIN, 102), (2 * FIRE, 107), (2 * LAST, 112), (2 * END, 116)], 2 * END + 6), 2 * END + 1, "real", 11, tail=8.4); R = B.R; skin = lambda b: np.interp(b, [0, FIRE - 1, FIRE, END], [.9, -1.5, .8, -.1])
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
    for p, m, l, g in ((0, r, 5. if long else 2.8, 1.), (4, f, .9, .75), (5, step, .9, .75)):
        if not (long and p): y = iowa.play("bass", m, l * e + .1, .7 * g, how="pizz", pick=b % 3); B.add("bass", sosfilt(butter(2, 900, fs=SR, output="sos"), y), sec(B, b, p), .62)
def under(at, ch, n=8, long=False, left=(2, 4), g=1.):
    for k in range(n): c, d = ch[k % len(ch)], ch[(k + 1) % len(ch)]; low(at + k, c, d, long); (squeeze(B, at + k, [m + K for m in CH[c]], left, gain=g) if left else None)
def acc(at, notes, **k): kord(B, at, notes, scale=SC, **k)
def horns(at, notes, who=("sax",), loud="f", g=1.):
    for i, w in enumerate(who): lead(B, w, at, notes if i == 0 else third(notes), loud, gain=g * (1 if i == 0 else .7), pan=(.3, -.35)[i])
def pl(at, notes, g=1.): pluck(B, at, notes, g, .2)
def parts(name, at, call, ans): c1, a1, c2, a2, _ = S[name]; [(call(at + o, c), ans(at + o + 2, a)) for o, c, a in ((0, c1, a1), (4, c2, a2))]
ac = S["across"][4]; sc = S["stubborn"][4]; mc = S["minor"][4]; full = lambda b, n: (acc(b, n), horns(b, n, ("trumpet",), "mf", .75)); soft = lambda b, n: (acc(b, n), acc(b, third(n), gain=.5, graces=0))
parts("across", 0, acc, acc); under(4, ac[4:], 4, left=None)                                  # the tune, by itself; the drums fall in with its second half
parts("across", K2, lambda b, n: horns(b, n), acc); under(K2, ac)
parts("stubborn", STUB, pl, lambda b, n: (acc(b, n, gain=.9), pl(b, n, .5))); under(STUB, sc)
parts("across", K3, soft, full); under(K3, ac)
c1, a1, c2, a2, _ = S["across"]; pl(HUSH, c1, .8); pl(HUSH + 2, a1, .8)                        # only strings, seeds, hands, and the people
parts("minor", MIN, lambda b, n: horns(b, up(n, -12), g=1.1), lambda b, n: horns(b, up(n, -12), g=1.1)); under(MIN, mc, left=None)                                              # the sax alone, in the minor, over a tired drum
c1, a1, c2, a2, _ = S["minor"]; soft(MIN2, c2); horns(MIN2, c2, g=.6); acc(MIN2 + 2, a2); horns(MIN2 + 2, a2, g=.7); under(MIN2, mc[4:], 4)
solo = ([(2, 2, 79), (4, 2, 78), (6, 3, 74), (10, 2, 76)], [(0, 3, 79), (4, 2, 76), (6, 4, 74)], [(0, 2, 74), (2, 2, 78), (4, 2, 81), (6, 3, 78), (9, 3, 74)], [(0, 2, 72), (2, 2, 74), (4, 2, 78), (6, 5, 79)])   # it sings, it doesn't show off
for i, line in enumerate(solo): horns(SOLO + 2 * i, up(line, K - 12), loud="ff", g=1.15)
under(SOLO, ac); [pl(SOLO + k, up([(2, 1, m), (4, 1, m), (5, 1, m)]), .45) for k, m in ((1, 74), (3, 74), (5, 78))]
parts("across", LAST, lambda b, n: (acc(b, n), horns(b, n, ("sax", "trumpet"), g=.8)), lambda b, n: (soft(b, n), pl(b, n, .7))); under(LAST, ac)
c1, a1, c2, a2, _ = S["across"]                                                               # the last phrase once more, because nobody wants to stop
acc(TAG, a2); horns(TAG, a2, ("sax", "trumpet"), g=.8); pl(TAG, a2, .7); under(TAG, "GDG", 2)
for b in range(4, END):
    hush = HUSH <= b < MIN; tired = MIN <= b < MIN2
    if not hush: drum(b, {k: v for k, v in BAR.items() if k != 2 or b % 2} if tired else TURN if b in (STUB - 1, K3 - 1, SOLO - 1, LAST - 1) else {k: v for k, v in BAR.items() if k != 2 or b % 2}, 1., skin(b))
    maravanne(B, b, 1.3 if hush else 1.)
    if b >= K2 and not hush and not tired: triangle(B, b, 1.)
for b in range(2, END): claps(B, b, 1., (0, 3) if b < 4 or b >= LAST or HUSH <= b < MIN else (3,)) if not MIN <= b < MIN2 else None
drum(END, {0: ("boum", 1.2)}, 1., skin(END)); claps(B, END, 1.5, (0,)); B.add("bass", iowa.play("bass", 38, 3.4, .8, how="pizz"), B.T.at(2 * END), .7); tend = B.T.at(2 * END)
n = int(3.2 * SR); t = np.arange(n) / SR; air = np.interp(t, [0, .05, .4, 2.2, 3.2], [1.1, 1, .8, .3, 0])
for m, g in ((50, .6), (57, .6), (62, 1.), (66, .8), (69, .9), (74, .9)): B.add("kord", jam.bend(reed(m, 3.15, .7)[:n], -25 * np.clip((t - 1.6) / 1.5, 0, 1) ** 2)[:n] * air[:len(t)], tend, .062, -.08)     # the bellows run out
# the desk: how loud each is to an ear, against the accordion
for k in list(B.bus): MIX[k] = 1.
want = dict(kord=0, sax=.5, strings=0, trumpet=-4, skin=-4.5, chank=-12, bass=-15, hands=-13, seeds=-23, iron=-27); have = ear(B); MIX.update({k: 10 ** ((want[k] - have[k]) / 20) for k in want if k in have}); print("as it came:", have)
W = dict(kord=.30, sax=.34, strings=.24, trumpet=.42, skin=.15, chank=.34, bass=.03, hands=.35, seeds=.2, iron=.3)                                               # who stands how far back in the yard
dull = lambda y, hz, g: y - g * (y - sosfilt(butter(1, hz, fs=SR, output="sos"), y, axis=0)); dry = {k: v * MIX[k] for k, v in B.bus.items()}; late = dict(sax=.018, trumpet=.010, kord=.006, strings=-.004); dry = {k: np.roll(v, int(late.get(k, 0) * SR), 0) for k, v in dry.items()}; dry["kord"] = dull(dry["kord"], 2200, .68); dry["sax"] = dull(dry["sax"], 3000, .45); dry["trumpet"] = dull(dry["trumpet"], 3500, .35)
x = sum(yard(v, .95, W[k], 4) for k, v in dry.items()); lo = sosfilt(butter(2, 120, fs=SR, output="sos"), x, axis=0); hi = x - sosfilt(butter(1, 7000, fs=SR, output="sos"), x, axis=0); x = finish(x + .5 * lo - .25 * hi, .12)
def real(i): y, _ = sf.read(f"/var/tmp/sega/free/fs-{i}.wav"); return y / rms(y)
p = sosfilt(butter(2, 130, 'high', fs=SR, output='sos'), real(232174)[6 * SR:], axis=0); n = len(x); f = 3 * SR; q = np.tile(p, (2, 1)); q = p if len(p) >= n else np.r_[p[:-f], p[-f:] * np.linspace(1, 0, f)[:, None] + p[:f] * np.linspace(0, 1, f)[:, None], p[f:]]; q = q[:n]; at = lambda b: B.T.at(2 * b) + B.start; t = np.arange(len(q)) / SR
q = sosfilt(butter(1, 3200, fs=SR, output='sos'), q, axis=0) * np.interp(t, [0, 3, at(4), at(HUSH) - .5, at(HUSH) + 1, at(MIN2), at(END), at(END) + 1, at(END) + 4, at(END) + 8.4], [.016, .016, .009, .009, .016, .009, .009, .018, .016, 0])[:, None]; x[:len(q)] += q                    # somebody's always talking
l = sosfilt(butter(1, 3200, fs=SR, output='sos'), real(138112), axis=0) * .020; a = int((at(END) + 2.3) * SR); m = min(len(l), len(x) - a); x[a:a + m] += l[:m] * (np.clip(np.linspace(1.7, 0, m), 0, 1) ** 1.5)[:, None]; x *= np.clip((len(x) / SR - np.arange(len(x)) / SR) / .5, 0, 1)[:, None]; sf.write(OUT, x, SR)
at = lambda b: B.T.at(2 * b) + B.start; lev = lambda a, b: round(float(20 * np.log10(rms(x[int(at(a) * SR):int(at(b) * SR)]))), 1); band = lambda a, b: round(float(20 * np.log10(rms(sosfilt(butter(2, (a, b), "band", fs=SR, output="sos"), x.mean(1))))), 1)
P = [("tune", 0), ("drums in", 4), ("sax calls", K2), ("stubborn", STUB), ("tune 3", K3), ("hush", HUSH), ("minor sax", MIN), ("minor 2", MIN2), ("solo", SOLO), ("last", LAST), ("tag", TAG), ("end", END)]
print(round(len(x) / SR, 1), "s", ear(B), "low", band(35, 130), "middle", band(250, 2000), "high", band(3000, 12000)); print("  ".join(f"{k} {int(at(a) // 60)}:{at(a) % 60:04.1f} ({lev(a, b)})" for (k, a), (_, b) in zip(P, P[1:])), f"end {int(at(END) // 60)}:{at(END) % 60:04.1f}")
