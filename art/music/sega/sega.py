#!/usr/bin/env -S uv run -q --no-project --with numpy --with scipy --with soundfile python
"""sega.py [OUT] [real|half|none]: the whole séga. Bars of two beats. It gets faster from the first stroke to the last, the way theirs did (97 to 117 in nine minutes); nobody decides it. Ends on a stroke."""
import sys, drums; from band import *; from tunes import T
OUT = sys.argv[1] if len(sys.argv) > 1 else "sega.wav"; HOW = sys.argv[2] if len(sys.argv) > 2 else "real"; by = dict(real=1., half=.5, none=0.)[HOW]
for k in LEAN: LEAN[k] = tuple(by * x for x in LEAN[k])
# where things are, in bars
START, A1, B1, BREAK1, C1, BUILD, A2, D1, BREAK2, BOTH, LAST, TAG, END = 0, 8, 24, 40, 48, 64, 72, 88, 104, 112, 128, 144, 150
B = Band(Time([(0, 98), (2 * A1, 102), (2 * C1, 110), (2 * BREAK2, 118), (2 * TAG, 125), (2 * END, 129)], 2 * END), 2 * END + 1, "real", 7, tail=1.6); R = B.R
skin = lambda b: np.interp(b, [0, BREAK2 - 1, BREAK2, END], [.9, -1.1, .7, -.1])                 # the skin comes warm from the fire, goes slack, and somebody holds it to the fire again before the second break
S = dict(T); S["kitchen"] = (T["kitchen"][0], [(0, 2, 69), (2, 1, 69), (3, 2, 71), (5, 1, 69), (6, 3, 66), (9, 3, 69)], T["kitchen"][2], T["kitchen"][3], T["stubborn"][4])      # so that it fits over the stubborn one
SCALE = {"G": (0, 2, 4, 6, 7, 9, 11), "E": (0, 2, 4, 6, 7, 9, 11)}
def third(notes, steps=2):
    """the same line, two steps of the scale higher (or lower)"""
    s = [o * 12 + k for o in range(3, 9) for k in SCALE["G"]]; return [(p, l, s[min(range(len(s)), key=lambda i: abs(s[i] - m)) + steps]) for p, l, m in notes]
def tune(name, at, caller, rounds=2, voices=1., over=None, echo=None, loud="mf", up=0):
    c1, a1, c2, a2, ch = S[name]; ch = ch.split()
    for r in range(rounds):
        o = at + 8 * r
        for k in range(8): bass(B, o + k, ch[k], ch[(k + 1) % 8], 1.)
        for who, pan in caller: lead(B, who, o, c1, loud, up + (12 if who == "flute" else 0), pan); lead(B, who, o + 4, c2, loud, up + (12 if who == "flute" else 0), pan)
        answer(B, o + 2, a1, voices); answer(B, o + 6, a2, voices)
        if over and r >= over[1]: answer(B, o + 2, third(a1), voices * .6, (0,)); answer(B, o + 6, third(a2), voices * .6, (0,))
        if echo: lead(B, echo[0], o + 2, third(a1, echo[1]), "mp", 0, echo[2]); lead(B, echo[0], o + 6, third(a2, echo[1]), "mp", 0, echo[2])
def oh(bar, place, m=74, loud=1., l=1.): answer(B, bar, [(place, l, m)], loud)
# the drums, all the way through
ROLL = {0: ("boum", 1.), 1: ("tak", .5), 2: ("TAK", .7), 3: ("TAK", .8), 4: ("tak", .6), 4.5: ("tak", .6), 5: ("TAK", .95)}; TURN = {0: ("boum", 1.), 1: ("ti", .3), 2: ("TAK", .6), 3: ("boum", .6), 4: ("TAK", .7), 5: ("TAK", .9)}
RUN = {0: ("TAK", .7), .5: ("tak", .4), 1: ("tak", .5), 1.5: ("tak", .45), 2: ("TAK", .7), 3: ("boum", .9), 4: ("boum", .7), 5: ("TAK", 1.)}; LOW = {0: ("boum", .75), 2: ("tak", .3), 3: ("boum", .35), 5: ("TAK", .45)}
for b in range(END):
    brk = BREAK1 <= b < C1 or BREAK2 <= b < BOTH; P = dict(BAR)
    if b in (START,): P = {0: ("boum", 1.), 3: ("TAK", .6), 5: ("TAK", .6)}
    elif b % 8 == 7: P = ROLL
    elif b % 4 == 3: P = TURN
    elif brk and b % 2: P = RUN if b % 4 == 1 else TURN
    elif R.random() < .18: P[1] = ("boum", .4)
    ravanne(B, b, P, 1.12 if brk else 1., skin(b))
    if b >= 4: maravanne(B, b, 1.25 * (1.2 if brk else 1))
    if b >= 6: triangle(B, b, 1.2 if b >= A2 else .9)
    if b >= BUILD or brk: ravanne(B, b, LOW if not brk else {**LOW, 1: ("tak", .35), 4: ("tak", .4)}, .6, skin(b) - 3.2, .3)
    if B1 <= b < C1 or b >= A2: claps(B, b, 1.3 if brk else .9)
    if brk: claps(B, b, .8, (5,))
# the tunes
tune("stubborn", A1, [("clarinet", -.15)])
tune("kitchen", B1, [("violin", .2)], over=(1, 1))
for b in range(BREAK1, C1): oh(b, 3 if b % 2 else 0, 74 if b % 4 < 2 else 76, .9); (oh(b, 5, 74, .7) if b % 2 else None)
tune("minor", C1, [("trumpet", -.1)], echo=("clarinet", -2, .25))
for b in range(BUILD, A2):                                                                   # the one note, more and more of them on it
    k = b - BUILD; bass(B, b, "D", "D" if k < 7 else "G"); answer(B, b, [(p, 1, 74) for p in range(6)] if k % 2 else [(0, 2, 74), (2, 1, 74), (3, 3, 74)], .45 + .09 * k, (0, -12) if k > 3 else (-12,))
    if k >= 4: lead(B, "trumpet", b, [(p, 1, 74) for p in range(6)], "mp" if k < 6 else "f", 0, .2)
tune("stubborn", A2, [("clarinet", -.2), ("violin", .25)], over=(1, 0), loud="f")
tune("offbeat", D1, [("flute", .15)], over=(1, 1), echo=("violin", -2, .3))
for b in range(BREAK2, BOTH): oh(b, 0, 74, .9, 2); oh(b, 3, 76 if b % 2 else 71, .9); (oh(b, 5, 74, .9) if b % 2 else None)
def both(at, rounds):
    tune("stubborn", at, [("clarinet", -.25), ("trumpet", -.05)], rounds, 1.05, loud="f"); c1, a1, c2, a2, _ = S["kitchen"]
    for r in range(rounds):
        o = at + 8 * r
        for off, c in ((0, c1), (2, a1), (4, c2), (6, a2)): lead(B, "violin", o + off, c, "f", 0, .3); lead(B, "flute", o + off, c, "mf", 12, .15)
both(BOTH, 2); both(LAST, 2)
for r in (0, 1): answer(B, LAST + 8 * r + 2, third(S["stubborn"][1]), .7, (0,)); answer(B, LAST + 8 * r + 6, third(S["stubborn"][3]), .7, (0,))
for b in range(TAG, END):                                                                    # once more on the one note, and stop
    k = b - TAG; bass(B, b, ("G", "C", "G", "C", "D", "D")[k], ("C", "G", "C", "D", "D", "G")[k]); line = [(p, 1, 74) for p in range(6)]; answer(B, b, line, 1.1); lead(B, "clarinet", b, line, "f", 0, -.2); lead(B, "violin", b, third(line, (0, 2, 4, 2, 4, 5)[k]), "f", 0, .3); lead(B, "trumpet", b, line, "f", 0, 0)
B.hit("skin", "bendir", END, 0, "skin", .5, -.1, .95, which=0); B.hit("skin", "deep", END, 0, "skin", .3, .1, 1.1); answer(B, END, [(0, 1, 79)], 1.2); B.hit("iron", "ting", END, 0, "iron", .05); claps(B, END, 1.6, (0,)); B.add("bass", iowa.play("bass", 31 + 12, .5, .8, how="pizz"), B.T.at(2 * END), .8)
for who, m in (("clarinet", 79), ("violin", 83), ("trumpet", 74), ("flute", 91)): lead(B, who, END, [(0, 1, m)], "f", 0, 0)
x = mixed(B, .115); sf.write(OUT, x, SR); from balance import ear
print(round(len(x) / SR, 1), "s; peaks", round(float(abs(x).max()), 2), "; to an ear:", ear(B)); print({k: f"{int(B.T.at(2 * v) + .35) // 60}:{(B.T.at(2 * v) + .35) % 60:04.1f}" for k, v in dict(A=A1, B=B1, brk=BREAK1, C=C1, build=BUILD, A2=A2, D=D1, brk2=BREAK2, both=BOTH, last=LAST, tag=TAG, end=END).items()})
