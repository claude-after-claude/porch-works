#!/usr/bin/env -S uv run -q --no-project --with numpy --with scipy --with soundfile python
"""five.py [OUT]: the séga, by five people in one room: accordion, guitar, bass, a skin, and whoever's got the seeds and the triangle. In D. What goes wrong in it goes wrong on purpose:
the guitar isn't ready yet at the first entry; the bass lands a semitone short once and slides up; the accordion catches the key next door twice; the drummer misses a stroke; the triangle goes once more after the end."""
import sys; from box import *; from tunes import T; from balance import ear
OUT = sys.argv[1] if len(sys.argv) > 1 else "six.wav"; SEED = int(sys.argv[2]) if len(sys.argv) > 2 else 7; K = -5; LOW = -1.
A1, B1, A2, SOLO, SKIN, A3, A4, A5, TAG, END = 8, 16, 24, 32, 40, 46, 54, 62, 70, 74
B = Room([(0, 98), (6, 101), (2 * A1, 103), (2 * A2, 106), (2 * SOLO, 107), (2 * SKIN, 110), (2 * A3, 105), (2 * A4, 109), (2 * A5, 112), (2 * TAG + 4, 115), (2 * END - 2, 108), (2 * END, 84)], 2 * END + 1, SEED, 4.6); R = B.R
up = lambda notes, k=K: [(p, l, m + k) for p, l, m in notes]; S = {k: (*map(up, v[:4]), v[4].split()) for k, v in T.items()}; SC = sorted(o * 12 + (k + K) % 12 for o in range(3, 9) for k in (0, 2, 4, 6, 7, 9, 11))
step = lambda m, n: SC[min(range(len(SC)), key=lambda i: abs(SC[i] - m)) + n]; below = lambda notes: [step(m, -2) for _, _, m in notes]; above = lambda notes: [step(m, 2) for _, _, m in notes]
def tune(at, name, how=0., loud=.8, second=None, brush={}, parts=(0, 1, 2, 3), who=box, **k):
    for i in parts: n = S[name][i]; n = again(n, R, how, SC) if how else n; who(B, at + 2 * i, n, loud * (1.05 if i in (1, 3) else 1.), **({} if who is pick else dict(second=second(n) if second else None, brush=brush.get(i, ()))), **k)
skin_at = lambda b: np.interp(b, [4, SKIN - 1, SKIN + 5, A3, END], [.6, -.8, -1.1, .7, .1])                       # the skin goes slack, and is held to the fire behind the drummer's back
# the accordion, on its own; then the drummer, who gives himself two strokes
[box(B, 2 * i, S["across"][i], .98, left=S["across"][4][2 * i:2 * i + 2]) for i in range(4)]; skin(B, 3, {4: ("tak", .35), 5: ("TAK", .5)}, 1., .6)
tune(A1, "across", .45, .82); tune(B1, "stubborn", .0, .82, parts=(0, 2), who=pick); tune(B1, "stubborn", .3, .86, parts=(1, 3), brush={1: (6,)})
tune(A2, "across", .35, .92, second=below)
lick = [[(1, 1, 71), (2, 2, 76), (4, 2, 79), (6, 2, 76), (8, 1, 74), (9, 1, 72), (10, 2, 69)], [(0, 1, 69), (1, 1, 72), (2, 1, 74), (3, 2, 78), (5, 1, 76), (6, 4, 74)], [(0, 2, 79), (2, 2, 79), (4, 1, 81), (5, 1, 79), (6, 2, 78), (8, 2, 74), (10, 2, 71)], [(0, 1, 72), (1, 1, 74), (2, 1, 76), (3, 1, 78), (4, 1, 81), (5, 1, 78), (6, 1, 79), (7, 1, 76), (8, 1, 74), (9, 3, 79)]]; sch = "Em Am D G C Bm D G".split()
for i, n in enumerate(lick): box(B, SOLO + 2 * i, up(n), (.74, .8, .95, 1.)[i], brush=(4,) if i == 2 else (), second=below(up(n)) if i == 2 else None)
tune(A3, "across", .3, .74, who=pick); ch = S["across"][4]
box(B, A3 + 4, up([(0, 11, 62 + 5 - 0)]), .42, swell=[.25, .8, .9]); box(B, A3 + 6, up([(0, 5, 66), (6, 5, 71)]), .55, swell=[.5, .9, 1.1])                     # one long note underneath, growing
tune(A4, "across", .5, .9); tune(A5, "across", .35, 1., second=above)
for at in (TAG, TAG + 2): box(B, at, S["across"][3], .98, second=below(S["across"][3]))
# the guitar: strums when he isn't picking
def guitar(a, b, ch, hand=STRUM, g=1., loud=.7):
    for k in range(a, b):
        h = {p: q for p, q in hand.items() if p == 0 or p == 3 or R.random() < .88}
        if R.random() < .18: h[4] = (0, .3, .4)
        strum2(B, k, ch[(k - a) % len(ch)], h, g, loud)
strum2(B, A1 + 1, "G", {3: (1, .8, .6), 5: (0, .6, .6)}, 1.); guitar(A1 + 2, B1, ch[2:])                          # he was still putting his glass down
for o in (2, 6): guitar(B1 + o, B1 + o + 2, S["stubborn"][4][o:o + 2], loud=.62)
guitar(A2, SOLO, ch, loud=.78); guitar(SOLO, SKIN, sch, {0: (1, .5, .7), 2: (0, .5, .4), 3: (1, .8, .4), 5: (0, .7, .4)}, loud=.66); guitar(A4, A5, ch, loud=.76); guitar(A5, TAG, ch, loud=.9); guitar(TAG, END, ["D", "G", "D", "G"], loud=.92)
# the bass comes in from above, late in the first tune
def basses(a, b, ch, style="sega", **w): [walk(B, k, ch[(k - a) % len(ch)], ch[(k - a + 1) % len(ch)], style=style, wrong=k == w.get("wrong"), early=R.random() < .16) for k in range(a, b)]
basses(5, A1, ch[5:]); basses(A1, B1, ch); basses(B1, A2, S["stubborn"][4], "two"); basses(A2, SOLO, ch, wrong=A2 + 2); basses(SOLO, SKIN, sch); basses(A3, A4, ch, "two"); basses(A4, A5, ch); basses(A5, TAG, ch); basses(TAG, END, ["D", "G", "D", "G"])
# the skin
b0 = {0: ("boum", 1.), 3: ("TAK", .8), 5: ("TAK", .78), 1: ("ti", .2), 4: ("ti", .26), 2: ("tak", .42)}; turn = {0: ("boum", 1.), 2: ("tak", .55), 3: ("boum", .7), 5: ("TAK", 1.)}
ALONE = [{0: ("boum", 1.), 2: ("TAK", .8), 3: ("boum", .7), 5: ("TAK", .9)}, {0: ("boum", 1.), 1: ("tak", .45), 2: ("TAK", .85), 4: ("tak", .5), 5: ("TAK", 1.)}, {0: ("TAK", .9), 1: ("ti", .4), 2: ("tak", .5), 3: ("TAK", .95), 4: ("ti", .4), 5: ("tak", .6)}, {0: ("boum", 1.15), 3: ("TAK", .45)}, {0: ("boum", 1.), 2: ("boum", .75), 3: ("TAK", .95), 5: ("TAK", .85)}, {0: ("tak", .4), 1: ("tak", .45), 2: ("tak", .6), 3: ("TAK", .7), 4: ("TAK", .85), 5: ("TAK", 1.05)}]
for b in range(4, END):
    loud = .92 if b < A1 else .84 if A3 <= b < A3 + 4 else .92 if B1 <= b < A2 else 1.06 if b >= A5 else 1.
    P = ALONE[b - SKIN] if SKIN <= b < A3 else turn if b in (A1 - 1, A2 - 1, SOLO - 1, A4 - 1, A5 - 1, TAG - 1) else {k: v for k, v in b0.items() if k not in (2, 4) or R.random() < .62}
    if b == SOLO + 5: P = {5: ("TAK", .6)}                                                                     # lost it for a bar
    if b == SOLO + 6: P = {**b0, 0: ("boum", 1.25)}
    skin(B, b, P, loud * (1.12 if SKIN <= b < A3 else 1), float(skin_at(b)))
    seeds(B, b, .8 if A3 <= b < A4 else 1.); (iron(B, b, .8 if b < A2 else 1.) if b >= A1 and not A3 <= b < A3 + 4 else None)
    if b >= A1 - 2: clapping(B, b, 1.3 if SKIN <= b < A3 else .9 if b < A5 else 1.1, (0, 3) if SKIN <= b < A3 or b >= A5 else (3,), (0, 2) if b < A2 else (0, 1, 2, 3))
# the end: nobody quite together, the bellows run out, and the triangle hadn't noticed
skin(B, END, {0: ("boum", 1.2)}, 1.05, .1); clapping(B, END, 1., (0,)); strum2(B, END, "G", {0: (1, 1., 9.)}, 1.1, .95); walk(B, END, "G", "G", style="long", loud=.9)
for m in (57, 62, 66, 69, 74): box(B, END, [(0, 9, m)], .8, .62, swell=[1., .75, .12])
iron(B, END, 1., (0,)); iron(B, END + 1, .7, (5,))
# how loud each is to an ear, against the accordion
for k in B.bus: MIX[k] = 1.
want = dict(kord=0, keys=-26, guitar=-4, bass=-9, skin=-8, hands=-13, seeds=-21, iron=-24); have = ear(B); print("as it came:", have); body = lambda k, y: (lambda e: 20 * np.log10(np.sqrt((e[e > .15 * e.max()] ** 2).mean())))(np.sqrt(np.add.reduceat(sosfilt(butter(2, (40, 1200), "band", fs=SR, output="sos"), y.mean(1)) ** 2, np.arange(0, len(y), 4410)) / 4410))
dry = {k: v * 10 ** ((want[k] - have[k]) / 20) for k, v in B.bus.items()}; dry["bass"] = B.bus["bass"] * 10 ** ((body("kord", dry["kord"]) + LOW - body("bass", B.bus["bass"])) / 20)            # the bass is weighed where a bass is
if __name__ == "__main__":
    dull = lambda y, hz, g: y - g * (y - sosfilt(butter(1, hz, fs=SR, output="sos"), y, axis=0)); dry["kord"] = dull(dry["kord"], 2400, .5); x = in_the_room(dry, .30); x = x + air(len(x)) * rms(x) * 10 ** (-43 / 20); lo = sosfilt(butter(2, 110, fs=SR, output="sos"), x, axis=0); x = finish(x + .1 * lo, .12); x *= np.clip((len(x) / SR - np.arange(len(x)) / SR) / .8, 0, 1)[:, None]; sf.write(OUT, x, SR)
    at = lambda b: B.T.at(2 * b) + B.start; db = lambda y: round(float(20 * np.log10(rms(y))), 1); lev = lambda a, b: db(x[int(at(a) * SR):int(at(b) * SR)]); band = lambda a, b: db(sosfilt(butter(2, (a, b), "band", fs=SR, output="sos"), x.mean(1)))
    P = [("accordion", 0), ("skin in", 4), ("tune", A1), ("guitar calls", B1), ("tune, thirds", A2), ("solo", SOLO), ("skin alone", SKIN), ("guitar has it", A3), ("tune", A4), ("last", A5), ("tag", TAG), ("end", END)]; print(round(len(x) / SR, 1), "s  low", band(35, 130), "middle", band(250, 2000), "high", band(3000, 12000)); print("  ".join(f"{k} {int(at(a) // 60)}:{at(a) % 60:04.1f} ({lev(a, b)})" for (k, a), (_, b) in zip(P, P[1:])), f"end {int(at(END) // 60)}:{at(END) % 60:04.1f}")
