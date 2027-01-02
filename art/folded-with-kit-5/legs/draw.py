"""The end of the fifth creature folded with Kit (1 Jan 2027): my head, Kit's middle, my end.

    uv run -q --no-project --with numpy --with pillow --with opencv-python-headless python draw.py

Kit's sixty rows (../kit/strip-1.png, measured in the README) let three things through: two upright bands of slanting
blue stripes between near-black lines, and between them a thin gold band that leans to the right as it goes down.

What I made of them: two striped paper straws and a long gold spoon, standing in a tall stemmed glass of pink
sparkling drink. A drink with two straws is a drink for two. The creature ends on one leg: a stem and a foot.
A cork and its wire cage lie beside it. The one idea about the light: it comes from the upper left, crosses the
drink, and lands pink on the paper to the right of the foot.

Wrong on purpose: the left-hand straw goes straight through the waterline. The right straw and the spoon are
displaced and widened by the drink, as they must be; the water forgot to bend the other.

Nothing here is a photograph: every outline and every stroke is in this file (../hand.py lays them). What glass,
drink and straws do was looked at first (looking/NOTES.md). Canvas units, 1000 by 700; the picture is 1500 by 1050.
"""
import math
import re
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
from hand import Drawing, chaikin, resample, P  # noqa: E402

W, H, PX = 1000, 700, 1.5
PAPER = np.array([248, 231, 211], np.float32)
D = Drawing(W, H, seed=2028)
rng = np.random.default_rng(5)


def ramp(stops, n):
    xs = [s[0] for s in stops]
    t = (np.arange(n) + 0.5) / n
    return [tuple(int(round(np.interp(v, xs, [s[1][c] for s in stops]))) for c in range(3)) for v in t]


WANT = {}


def family(tag, stops, n):
    labels = ["%s%02d" % (tag, i) for i in range(n)]
    WANT.update(dict(zip(labels, ramp(stops, n))))
    return labels


LIQ = family("q", [(0, (118, 24, 46)), (0.35, (184, 50, 72)), (0.6, (222, 94, 102)), (0.85, (242, 158, 148)), (1, (250, 204, 192))], 8)
CORK = family("c", [(0, (112, 78, 46)), (0.5, (176, 136, 92)), (1, (222, 190, 146))], 5)
WANT.update(kdark=(51, 46, 50), kblue=(70, 102, 158), kgold=(220, 172, 81),                       # Kit's three inks, as measured
            sblue=(96, 80, 142), sline=(74, 28, 44), sgold=(232, 150, 70), sgoldd=(170, 92, 48),    # the same things seen through the drink
            gl0=(118, 124, 130), gl1=(166, 172, 176), tint=(236, 227, 214), white=(244, 241, 235),
            sh0=(196, 184, 178), sh1=(220, 208, 198), ca0=(238, 150, 146), ca1=(246, 190, 176), ca2=(250, 214, 198),
            wire=(104, 108, 116), wirel=(196, 200, 204), foil=(196, 160, 72),
            ant=(40, 30, 28), pinkc=(226, 96, 130), yellowc=(238, 196, 66), greenc=(86, 156, 100))

# ---------------------------------------------------------------------------------------------------------------
# what Kit sent, at my upper edge (picture px / 1.5; the strip's last row is my y = 0)
STRAW_L = (864 / 1.5, 916 / 1.5)                 # outer edges of the left band
STRAW_R = (1008 / 1.5, 1060 / 1.5)
LINE = 4.0                                       # the near-black lines: 6 px
STRIPE_T, STRIPE_D, STRIPE_DROP = 33 / 1.5, 15.5 / 1.5, 4.0 / 36.0      # period, depth, drop per unit across
STRIPE_Y0 = 2 / 1.5                              # the next stripe's upper left corner, below Kit's last row
ROD_X0, ROD_LEAN, ROD_W = (963 + 979) / 2 / 1.5 + 0.6, 3.0 / 59.0, 15.5 / 1.5   # the gold band: its middle at y = 0, its lean, its width with both lines

# the glass: a stemmed glass seen from the side and a little above (the rim opens least, the foot most); its axis
# is between the straws. Bowl 1.25 times as tall as wide, stem 0.55 of its width, foot 0.88 (looking/NOTES.md).
AX = (STRAW_L[0] + STRAW_R[1]) / 2               # 641.3
RIM_Y, RIM_A, RIM_B = 112.0, 128.0, 11.0
SURF_Y = 176.0
BOT_Y, STEM_Y, FOOT_Y = 434.0, 442.0, 598.0
FOOT_A, FOOT_B = 112.0, 27.0
PROFILE = [(RIM_Y, 128.0), (200.0, 124.0), (300.0, 117.0), (370.0, 106.0), (405.0, 92.0), (424.0, 70.0), (BOT_Y, 40.0), (440.0, 16.0)]   # (y, half width)


def half(y):
    p = np.asarray(PROFILE)
    return float(np.interp(y, p[:, 0], p[:, 1]))


SURF_A, SURF_B = half(SURF_Y), 15.0
MAG = 1.33            # a round glass of drink stretches what stands in it sideways about its own axis (looking/NOTES.md)


def under(x, mag=MAG):
    """Where a thing at x inside the drink is seen through it."""
    return AX + (x - AX) * mag


def rod_x(y):
    return ROD_X0 + ROD_LEAN * y


def front(x):
    """The height of the surface's front edge at x: below it a thing is seen through the side of the glass."""
    return SURF_Y + SURF_B * math.sqrt(max(0.0, 1 - ((x - AX) / SURF_A) ** 2))


# ---------------------------------------------------------------------------------------------------------------
# on the paper, to the right (light from the upper left): the foot's pale shadow, the stem's thin one, and the
# bowl's, far out, which is not dark: the drink is a lens and throws its own colour inside its own shadow
# (Canvas 3: a pink oval lying alone out there read to both cold lookers as "a small spilled puddle". A cast
# shadow has the shape of what casts it.) So the whole glass lies there in shadow, stretched to the right: its foot,
# its stem as a thin band, its bowl as a bell that opens away from us, the straws' two thin shadows running on past
# it; pale, because clear glass hardly stops the light; and the pink only where the drink is.
GY = FOOT_Y + 6
K_SH, SQ, SLOPE = 0.80, 0.22, 0.04              # a unit of height is this long in shadow; depth is squashed; it drifts toward us


def sh_pt(h, w):
    """Where a point of the glass at height h above the paper, w to the side of the axis (in depth), casts its shadow."""
    s_ = K_SH * h
    return (AX + 10 + s_, GY + 12 + SLOPE * s_ + SQ * w)


# the foot's shadow, just beside it, and the stem's: a thin grey band that leads the eye out to the light
D.part([(AX + FOOT_A * 0.92 * math.cos(a) + 26, GY + 14 + FOOT_B * 0.8 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 24, endpoint=False)],
       [[(AX - 70, GY + 14), (AX + 130, GY + 14)]], 6.0, ["sh0", "sh0", "sh1"], lambda x, y: 0.2 + 0.004 * (x - AX + 60), piece=40, smooth=1)
D.fixed([sh_pt(100, 0), sh_pt(136, 0), sh_pt(172, 0)], [4.4, 3.8, 3.4], "sh0", kind="round")
# the bowl's shadow is not dark: a fan that opens to the right and runs off the paper, pale grey at its edges, and
# inside it the drink's own colour, brightest along the middle where the lens gathers. (Canvas 3's lone oval was "a
# spilled puddle"; a first redrawing with outlines and a rim was a second glass lying down.) No outlines; the pink
# goes into the grey while it is wet.
ys_sh = np.linspace(BOT_Y + 4, 150, 18)
fan = [sh_pt(FOOT_Y - y, -half(y) * 1.12) for y in ys_sh] + [sh_pt(FOOT_Y - y, half(y) * 1.12) for y in ys_sh[::-1]]
D.part(fan, [[sh_pt(FOOT_Y - BOT_Y, 0), sh_pt(FOOT_Y - 150, 0)]], 6.0, ["sh1", "sh1", "tint"], lambda x, y: 0.4, piece=40, smooth=1)
ys_dr = np.linspace(BOT_Y, SURF_Y + 6, 16)
glow = [sh_pt(FOOT_Y - y, -half(y) * 0.86) for y in ys_dr] + [sh_pt(FOOT_Y - y, half(y) * 0.86) for y in ys_dr[::-1]]


def glow_tone(x, y):
    s_ = x - AX - 10
    mid = GY + 12 + SLOPE * s_
    wid = max(6.0, SQ * half(FOOT_Y - s_ / K_SH) * 0.86)
    return 0.20 + 0.75 * math.exp(-((y - mid) / (0.55 * wid)) ** 2)


D.part(glow, [[sh_pt(FOOT_Y - BOT_Y, 0), sh_pt(FOOT_Y - SURF_Y, 0)]], 5.6, ["ca0", "ca1", "ca1", "ca2", "ca2"], glow_tone, piece=20, smooth=1)
D.one([sh_pt(FOOT_Y - y, 1.0) for y in (420, 360, 300, 240)], [1.4, 2.6, 3.0, 2.0], "ca2", piece=120)                          # the brightest thread of it
for dx_ in (sum(STRAW_L) / 2 - AX, under(sum(STRAW_R) / 2) - AX):                                                            # the straws stand in the light: two dimmer stripes in it
    D.one([sh_pt(FOOT_Y - y, dx_ * 0.8) for y in (376, 330, 270, 210)], 2.4, "ca0", piece=120)
D.dry()

# ---------------------------------------------------------------------------------------------------------------
# the drink: palest in the middle and at the surface line, deepest at the very bottom and in a thin line along each wall
ys_ = (200, 260, 300, 340, 370, 390, 405, 416, 424, 430, BOT_Y)
liq = [(AX - SURF_A, SURF_Y)] + [(AX - half(y), y) for y in ys_] + [(AX, BOT_Y + 5)] + [(AX + half(y), y) for y in ys_[::-1]] + \
      [(AX + SURF_A, SURF_Y)] + [(AX + SURF_A * math.cos(a), SURF_Y + SURF_B * math.sin(a)) for a in np.linspace(0.15, math.pi - 0.15, 12)]


def liq_tone(x, y):
    u = (x - AX) / max(half(y), 1.0)
    t = 0.86 - 0.40 * abs(u) ** 1.8
    t += 0.06 * math.exp(-((u - 0.30) / 0.25) ** 2)                 # the light has crossed it: a little more on the far side
    t -= 0.30 * max(0.0, (y - 350) / 84.0) ** 1.4                   # deeper toward the bottom
    t += 0.05 * max(0.0, 1 - (y - SURF_Y) / 40.0)                   # and palest under the surface line
    return t


D.part(liq, [[(AX - 110, 190), (AX - 104, 330), (AX - 60, 426)], [(AX, 190), (AX, 436)], [(AX + 110, 190), (AX + 104, 330), (AX + 60, 426)]], 7.0, LIQ, liq_tone, piece=26, smooth=1)
# its surface, seen from a little above: a paler ellipse, and a thin white ring of foam round it
surf = [(AX + SURF_A * math.cos(a), SURF_Y + SURF_B * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 32, endpoint=False)]
D.part(surf, [[(AX - SURF_A, SURF_Y), (AX + SURF_A, SURF_Y)]], 5.0, LIQ, lambda x, y: 0.84 + 0.10 * (x - AX) / SURF_A, piece=40, smooth=1)
D.dry()

# ---------------------------------------------------------------------------------------------------------------
# the straws and the spoon. Above the waterline they are Kit's print, flat and whole. Seen from a little above, a
# thing standing in a drink is in three pieces: in air; a short piece seen down through the surface; and, from the
# surface's front edge down, the piece seen through the side of the glass, moved away from the axis and a third
# wider, its stripes as deep as before. All but the left-hand straw, which goes straight on (the fault: with the
# right one unbent instead, the widened spoon stood in front of it and nobody could have seen).


def straw(x0, x1, y_from, y_to, line, blue, gap_fill=None, lay=2):
    """A length of straw between two heights, its outer edges at x0 and x1."""
    w = x1 - x0
    lw = LINE * w / (STRAW_L[1] - STRAW_L[0])
    xi0, xi1 = x0 + lw * 0.8, x1 - lw * 0.8
    bw = lw * 0.62                                                     # the brush for a line: paint spreads by half as much again
    if gap_fill:                                                       # in the drink, the paper between stripes is the drink's light
        for xx in np.arange(xi0 + 2.5, xi1, 5.0):
            D.fixed([(xx, y_from), (xx, y_to)], 6.0, gap_fill, kind="flat")
    for k in range(int(math.floor((y_from - STRIPE_Y0) / STRIPE_T)) - 1, int((y_to - STRIPE_Y0) / STRIPE_T) + 2):
        ys = STRIPE_Y0 + k * STRIPE_T
        drop = STRIPE_DROP * (STRAW_L[1] - STRAW_L[0] - 2 * LINE * 0.8)  # the same drop across a wider straw: the slant is shallower
        for part in range(2):                                          # a stripe is two passes of a flat brush
            ya = ys + STRIPE_D * (0.27 + 0.46 * part)
            a, b = (xi0, ya), (xi1, ya + drop)
            if a[1] < y_from + 1.5 or b[1] > y_to - 1.5:
                continue
            for _ in range(lay):
                D.fixed([a, b], STRIPE_D * 0.56, blue, kind="flat")
    for xx in (x0 + lw * 0.45, x1 - lw * 0.45):
        for _ in range(lay):
            D.fixed([(xx, y_from), (xx, (y_from + y_to) / 2), (xx, y_to)], bw, line, kind="flat")


def rod(y_from, y_to, wet, mag=1.0):
    pts = [(under(rod_x(y), mag), y) for y in np.linspace(y_from, y_to, 8)]
    w = ROD_W * mag
    for _ in range(2):
        D.fixed(pts, w * 0.5, "sgold" if wet else "kgold", kind="flat")
    for sgn in (-1, 1):
        for _ in range(2):
            D.fixed([(x + sgn * (w / 2 - w * 0.11), y) for x, y in pts], w * 0.16, "sline" if wet else "kdark", kind="flat")


# 1. through the side of the glass, from the surface's front edge down
BOT_L, BOT_R = 396.0, 360.0                                            # where each straw ends (the right one above the spoon's bowl)
xr0, xr1 = under(STRAW_R[0]), under(STRAW_R[1])
fl, fr, fs = front(sum(STRAW_L) / 2), front((xr0 + xr1) / 2), front(under(rod_x(SURF_Y)))
straw(STRAW_L[0], STRAW_L[1], fl, BOT_L, "sline", "sblue", gap_fill=LIQ[6])                      # THE FAULT: not moved, not widened
straw(xr0, xr1, fr, BOT_R, "sline", "sblue", gap_fill=LIQ[6])
for x0, x1, yb in ((STRAW_L[0], STRAW_L[1], BOT_L), (xr0, xr1, BOT_R)):                           # each straw's open end, seen a little from above
    D.fixed([(x0 + 1, yb), ((x0 + x1) / 2, yb + 5.5), (x1 - 1, yb)], [2.6, 3.2, 2.6], "sline", kind="round")
SPOON_Y = 366.0
rod(fs, SPOON_Y, True, mag=MAG)
bx, by = under(rod_x(SPOON_Y)), SPOON_Y                                 # the spoon's bowl, low in the drink: an egg, its hollow toward us
bowl = [(bx + 24 * s_ * math.sin(a) * (0.82 + 0.18 * math.cos(a)), by + 30 - 32 * math.cos(a)) for a, s_ in ((a, 1.0) for a in np.linspace(0, 2 * math.pi, 22, endpoint=False))]
D.part(bowl, [[(bx, by), (bx, by + 70)]], 5.0, ["sgoldd", "sgold", "sgold", "ca2"], lambda x, y: 0.55 - 0.018 * (x - bx) - 0.004 * (y - by - 30), piece=30, smooth=1)
D.fixed(bowl + bowl[:1], 2.2, "sline", kind="round")
D.fixed([(bx - 8, by + 10), (bx - 12, by + 30), (bx - 6, by + 48)], [1.6, 3.0, 1.6], "ca2", kind="round")                    # a light in its hollow
D.dry()
# 2. the short piece seen down through the surface, between where each thing goes in and the surface's front edge
straw(STRAW_L[0], STRAW_L[1], SURF_Y + 1, fl + 1, "sline", "sblue", gap_fill=LIQ[7], lay=1)
straw(STRAW_R[0], STRAW_R[1], SURF_Y + 1, fr + 1, "sline", "sblue", gap_fill=LIQ[7], lay=1)
rod(SURF_Y + 1, fs + 1, True, mag=1.0)
# 3. in air: Kit's three, come down from the fold, whole
straw(STRAW_L[0], STRAW_L[1], -6, SURF_Y + 1, "kdark", "kblue")
straw(STRAW_R[0], STRAW_R[1], -6, SURF_Y + 1, "kdark", "kblue")
rod(-6, SURF_Y + 1, False)
D.dry()

# the foam: a thin white ring at the surface's edge, and a small bright foot of meniscus where each thing goes in
D.fixed([(AX + (SURF_A - 1) * math.cos(a), SURF_Y + SURF_B * math.sin(a)) for a in np.linspace(math.pi + 0.05, 2 * math.pi - 0.05, 30)], 1.6, LIQ[7], kind="round")
ringp = [(AX + (SURF_A - 2) * math.cos(a), SURF_Y + (SURF_B - 1) * math.sin(a)) for a in np.linspace(0.06, math.pi - 0.06, 40)]
skip = [(STRAW_L[0] - 3, STRAW_L[1] + 3), (xr0 - 3, xr1 + 3), (under(rod_x(SURF_Y)) - 11, under(rod_x(SURF_Y)) + 11)]
run = []
for q in ringp:
    if any(a < q[0] < b for a, b in skip):
        if len(run) > 1:
            D.fixed(run, 2.0, "white", kind="round")
        run = []
    else:
        run.append(q)
if len(run) > 1:
    D.fixed(run, 2.0, "white", kind="round")
for x0, x1 in ((STRAW_L[0], STRAW_L[1]), (STRAW_R[0], STRAW_R[1]), (rod_x(SURF_Y) - 7, rod_x(SURF_Y) + 7)):
    D.fixed([(x0 - 2, SURF_Y + 1), ((x0 + x1) / 2, SURF_Y + 4), (x1 + 2, SURF_Y + 1)], [1.2, 2.0, 1.2], "white", kind="round")
# bubbles: dots in upright chains from a few points where they cling (the straws' ends, the spoon, the bottom)
for x0, y0, n in ((STRAW_L[0] - 6, BOT_L + 2, 9), (STRAW_L[1] + 6, 330, 6), (xr1 + 5, BOT_R, 8), (xr0 - 2, BOT_R + 4, 3), (bx - 30, by + 50, 10), (AX - 12, 428, 11), (AX + 40, 420, 9), (AX - 92, 360, 7)):
    yy = y0
    for i in range(n):
        yy -= rng.uniform(15, 27)
        if yy < front(x0) + 8:
            break
        xx = x0 + rng.uniform(-2.5, 2.5) + 1.5 * math.sin(i * 1.3)
        r = 1.5 + 0.2 * i
        D.fixed([(xx - 0.6, yy), (xx + 0.6, yy + 0.4)], 2 * r, "ca2", kind="round")
        D.fixed([(xx - r * 0.5, yy + r * 0.7), (xx + r * 0.5, yy + r * 0.8)], 1.2, LIQ[2], kind="round")

# ---------------------------------------------------------------------------------------------------------------
# the glass itself. Bare glass is almost nothing: the rim, a darker line at each wall, and one thin white light the
# whole height. Above the drink, the faintest tint so that the light has something to be lighter than.
for xx in np.arange(AX - RIM_A + 8, AX + RIM_A - 6, 4.4):
    if any(a - 5 < xx < b + 5 for a, b in (STRAW_L, STRAW_R, (rod_x(140) - 8, rod_x(140) + 8))) or abs(xx - (AX - RIM_A + 30)) < 6:
        continue
    y_a = RIM_Y + RIM_B * math.sqrt(max(0.0, 1 - ((xx - AX) / RIM_A) ** 2)) + 3
    y_b = SURF_Y - SURF_B * math.sqrt(max(0.0, 1 - ((xx - AX) / SURF_A) ** 2)) - 2
    if y_b - y_a > 6:
        D.fixed([(xx, y_a), (xx, y_b)], 6.4, "tint", kind="flat")
rim = [(AX + RIM_A * math.cos(a), RIM_Y + RIM_B * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 56)]
D.fixed(rim[28:], 1.3, "gl1", kind="round")                               # the far edge
D.fixed(rim[:29], 1.7, "gl0", kind="round")                               # the near edge
D.fixed(rim[16:25], [1.0, 1.8, 2.4, 2.6, 2.6, 2.4, 1.8, 1.4, 1.0], "white", kind="round")
for sgn in (-1, 1):
    side = [(AX + sgn * half(y), y) for y in (RIM_Y, 150, SURF_Y, 240, 300, 340, 370, 390, 405, 416, 424, 430, BOT_Y, 440)]
    D.one(side, 1.8, "gl0" if sgn > 0 else "gl1", piece=90)
    D.one([(AX + sgn * (half(y) - 1.6), y) for y in (SURF_Y + 8, 240, 300, 340, 370, 390, 405, 416, 424)], 2.2, LIQ[0] if sgn > 0 else LIQ[1], piece=90)     # the drink is deepest against the wall
# the one light, the whole height of the bowl, over bare glass and drink alike
D.one([(AX - half(y) + 15 + 0.03 * (y - RIM_Y), y) for y in (128, 170, 230, 300, 360, 400)], [1.6, 3.2, 3.8, 3.8, 2.8, 1.4], "white", piece=120)
D.one([(AX + half(y) - 11, y) for y in (214, 290, 360)], [1.0, 1.6, 1.0], "ca2", piece=120)
# the bottom of the bowl is thick glass: a bright lens where it joins the stem, and the drink's deepest colour above it
D.fixed([(AX - 26, BOT_Y + 2), (AX, BOT_Y + 7), (AX + 26, BOT_Y + 2)], [1.8, 3.2, 1.8], "ca2", kind="round")
# the stem: clear, the drink's colour at its base and its top, one light down it
stem = [(AX - 16, STEM_Y - 2), (AX - 11, 456), (AX - 8.5, 476), (AX - 8, 548), (AX - 11, 566), (AX - 22, 578), (AX - 40, 585),
        (AX + 40, 585), (AX + 22, 578), (AX + 11, 566), (AX + 8, 548), (AX + 8.5, 476), (AX + 11, 456), (AX + 16, STEM_Y - 2)]
D.part(stem, [[(AX, STEM_Y), (AX, 585)]], 4.0, ["ca0", "ca1", "tint", "tint", "ca1", "ca0"],
       lambda x, y: min(0.99, max(0.0, 0.5 + (0.48 if y > 566 else -0.45 if y < 462 else 0.0) * (1 if True else 0) * (1.0)) ) if abs(x - AX) < 40 else 0.5, piece=30)
D.one(stem[:7], 1.5, "gl1", piece=120); D.one(stem[7:], 1.7, "gl0", piece=120)
D.one([(AX - 4, 462), (AX - 3.5, 510), (AX - 4.5, 560)], [1.2, 2.0, 1.2], "white", piece=120)
# the foot: a low cone of glass on the paper, open to us; the drink's pink lies in its middle; its near edge catches the light
foot = [(AX + FOOT_A * math.cos(a), FOOT_Y + FOOT_B * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 48, endpoint=False)]
D.part(foot, [[(AX - FOOT_A, FOOT_Y), (AX + FOOT_A, FOOT_Y)]], 5.0, ["tint", "tint", "ca2", "ca1", "ca0"],
       lambda x, y: 0.1 + 0.88 * math.exp(-(((x - AX - 8) / 38.0) ** 2 + ((y - FOOT_Y + 4) / 12.0) ** 2)), piece=30, smooth=1)
D.fixed(foot[24:] + foot[:1], 1.3, "gl1", kind="round")
D.fixed(foot[:25], 1.9, "gl0", kind="round")
D.fixed(foot[13:22], [1.0, 1.8, 2.6, 3.0, 3.0, 2.6, 1.8, 1.4, 1.0], "white", kind="round")
D.fixed([(AX - 40, 585), (AX - 74, 590), (AX - 100, FOOT_Y - 4)], [1.4, 1.2, 1.0], "gl1", kind="round")               # the cone's two slopes
D.fixed([(AX + 40, 585), (AX + 74, 590), (AX + 100, FOOT_Y - 4)], [1.5, 1.3, 1.0], "gl0", kind="round")

# ---------------------------------------------------------------------------------------------------------------
# beside it: a champagne cork on its side (a mushroom: head, waist, shank) and its wire cage (see-through: a small
# top ring and a domed cap, four twisted legs, a belt, and the twisted loop you open it by)
D.dry()
CX, CY, HD = 410.0, 586.0, 42.0                                         # the cork's middle, and half its head's width
cork = [(CX + 44, CY - HD * 0.93), (CX + 56, CY - HD * 0.6), (CX + 60, CY), (CX + 56, CY + HD * 0.6), (CX + 44, CY + HD * 0.93),          # the head, a dome, to the right
        (CX + 30, CY + HD), (CX + 20, CY + HD * 0.86), (CX + 14, CY + HD * 0.78),                                                         # under the head, in to the waist
        (CX - 16, CY + HD * 0.82), (CX - 46, CY + HD * 0.9), (CX - 53, CY + HD * 0.5), (CX - 54, CY - HD * 0.5), (CX - 46, CY - HD * 0.9), # the shank, swollen, and its flat end
        (CX - 16, CY - HD * 0.82), (CX + 14, CY - HD * 0.78), (CX + 20, CY - HD * 0.86), (CX + 30, CY - HD)]
D.part([(CX - 40, CY + HD - 2), (CX + 60, CY + HD - 10), (CX + 104, CY + HD - 4), (CX + 110, CY + HD + 8), (CX + 60, CY + HD + 14), (CX - 44, CY + HD + 10)],
       [[(CX - 40, CY + HD + 4), (CX + 108, CY + HD + 2)]], 6.0, ["sh0", "sh0", "sh1"], lambda x, y: 0.2 + 0.006 * (x - CX + 40), piece=40)      # its shadow, to the right like the glass's                              # its dark contact line and shadow
D.part(cork, [[(CX - 54, CY), (CX + 60, CY)]], 4.6, CORK, lambda x, y: 0.86 - 0.62 * ((y - CY + HD) / (2 * HD)) ** 1.3 + 0.07 * math.sin(x / 2.9 + y / 2.1), piece=12, smooth=1)
D.fixed([(CX - 49, CY - HD * 0.86), (CX - 54, CY), (CX - 49, CY + HD * 0.86)], [1.4, 2.0, 1.4], CORK[0], kind="round")
D.fixed([(CX + 16, CY - HD * 0.78), (CX + 19, CY), (CX + 16, CY + HD * 0.78)], [1.2, 2.0, 1.2], CORK[1], kind="round")      # the waist's shade under the head
for xx in (CX - 34, CX - 20):                                                                                                               # printed round the shank
    D.fixed([(xx, CY - HD * 0.8), (xx + 3, CY), (xx, CY + HD * 0.8)], [1.2, 1.8, 1.2], CORK[0], kind="round")
for _ in range(16):                                                                                                                         # it is grainy
    xx, yy = CX + rng.uniform(-46, 52), CY + rng.uniform(-HD * 0.7, HD * 0.7)
    D.fixed([(xx, yy), (xx + rng.uniform(2, 5), yy + rng.uniform(-1, 1))], 1.3, CORK[int(rng.integers(0, 2))], kind="round")
D.dry()
BX, BY, BW = 286.0, 614.0, 44.0                                         # the cage: its belt's middle on the paper, and half the belt's width
for k_ in range(4):                                                    # the cage's shadow is wire too: thin lines to the right
    D.fixed([(BX + 14 + 9 * k_, BY + 6 + 2.2 * k_), (BX + 54 + 12 * k_, BY + 4 + 2.6 * k_)], 1.8, "sh1", kind="round")
D.fixed([(BX + BW * 0.6 + (BW * 0.9) * math.cos(a) + 38, BY + 9 + 8 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 22)], 1.6, "sh1", kind="round")
belt = [(BX + BW * math.cos(a), BY + 11 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 34)]
topr = [(BX + BW * 0.55 * math.cos(a), BY - 78 + 6.5 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 24)]
D.fixed(belt[17:], 1.4, "wire", kind="round")                           # the belt's far half, then the legs, then its near half
for a_ in (0.5, 2.1, 3.7, 5.3):
    t0 = (BX + BW * 0.55 * math.cos(a_), BY - 78 + 6.5 * math.sin(a_)); b0 = (BX + BW * math.cos(a_), BY + 11 * math.sin(a_))
    mid = ((t0[0] + b0[0]) / 2 + 5 * math.cos(a_), (t0[1] + b0[1]) / 2)
    D.fixed([t0, mid, b0], [1.6, 2.0, 1.6], "wire", kind="round")
    for f in np.linspace(0.12, 0.88, 7):                                                                                                   # each leg is two wires twisted
        qx, qy = t0[0] + (b0[0] - t0[0]) * f + 5 * math.cos(a_) * math.sin(math.pi * f), t0[1] + (b0[1] - t0[1]) * f
        D.fixed([(qx - 1.6, qy - 1.2), (qx + 1.6, qy + 1.2)], 1.2, "wirel", kind="round")
capd = [(BX + BW * 0.5 * math.cos(a), BY - 80 + 7 * math.sin(a) - 5 * max(0.0, -math.sin(a))) for a in np.linspace(0, 2 * math.pi, 22, endpoint=False)]
D.part(capd, [[(BX - BW * 0.5, BY - 82), (BX + BW * 0.5, BY - 82)]], 3.6, "foil", piece=30, smooth=1)
D.fixed(capd + capd[:1], 1.2, "wire", kind="round")
D.fixed([(BX - 12, BY - 85), (BX - 2, BY - 87), (BX + 8, BY - 85)], [1.0, 1.8, 1.0], "ca2", kind="round")
D.fixed(topr, 1.3, "wire", kind="round")
D.fixed(belt[:18], 1.8, "wire", kind="round")
D.fixed(belt[3:9], 1.2, "wirel", kind="round")
loop = [(BX + BW, BY), (BX + BW + 8, BY - 3), (BX + BW + 15, BY - 1), (BX + BW + 17, BY + 4), (BX + BW + 12, BY + 7), (BX + BW + 6, BY + 4), (BX + BW + 2, BY + 2)]
D.fixed(loop, 1.8, "wire", kind="round")

# confetti lying on the paper (flat: seen as low ovals), and three ants carrying it away
for x0, y0, lab in ((232.0, 648.0, "yellowc"), (342.0, 660.0, "pinkc"), (470.0, 652.0, "greenc"), (520.0, 668.0, "kblue"), (30.0, 652.0, "pinkc"), (418.0, 676.0, "yellowc"), (566.0, 650.0, "pinkc")):
    D.fixed([(x0 - 2.6, y0), (x0 + 2.6, y0)], 3.6, lab, kind="round")
for k, (ax_, lab) in enumerate(((196.0, "pinkc"), (140.0, "yellowc"), (86.0, "greenc"))):
    ay = 640.0 - 3.0 * (k % 2)
    D.fixed([(ax_ - 8, ay + 5.5), (ax_ + 8, ay + 5.5)], 2.4, "sh1", kind="round")
    for bx_, r_ in ((ax_ - 6.5, 3.0), (ax_ - 2.5, 2.4), (ax_ + 3.5, 3.6)):          # head (leading, to the left), thorax, abdomen
        D.fixed([(bx_ - 0.5, ay), (bx_ + 0.5, ay)], 2 * r_, "ant", kind="round")
    for lx, dx_ in ((ax_ - 4, -3.5), (ax_ - 2.5, 0.5), (ax_ - 1, 4.0)):
        D.fixed([(lx, ay + 1), (lx + dx_ * 0.6, ay + 3.2), (lx + dx_, ay + 6)], 1.2, "ant", kind="round")
    D.fixed([(ax_ - 8, ay - 2), (ax_ - 11, ay - 5.5), (ax_ - 13.5, ay - 4.5)], 1.2, "ant", kind="round")                                   # an antenna
    D.fixed([(ax_ - 6, ay - 2.5), (ax_ - 4.5, ay - 7)], 1.2, "ant", kind="round")                                                          # its jaws, holding the disc up
    D.fixed([(ax_ - 5.5, ay - 10.5), (ax_ - 2.5, ay - 11.5)], 7.6, lab, kind="round")

# ---------------------------------------------------------------------------------------------------------------
(HERE / "chunks").mkdir(exist_ok=True)
D.write(HERE / "chunks/00k-by-hand.lua")
(HERE / "targets.txt").write_text("".join("%s: %d,%d,%d\n" % (k, *v) for k, v in WANT.items()))

gives = {k: np.array(v, np.float32) for k, v in WANT.items()}
if (HERE / "targets.mixes.txt").exists():
    for l in open(HERE / "targets.mixes.txt"):
        m = re.match(r"\s*(\w+):.*\|\s*(\d+),\s*(\d+),\s*(\d+)\s*\|\s*(\d+),\s*(\d+),\s*(\d+)\s*\|", l)
        if m and m.group(1) in gives and tuple(int(m.group(i)) for i in (5, 6, 7)) == tuple(WANT[m.group(1)]):
            gives[m.group(1)] = np.array([int(m.group(i)) for i in (2, 3, 4)], np.float32)
mock = D.mock(gives, PAPER)
kit = np.array(Image.open(HERE.parent / "kit/strip-1.png").convert("RGB").resize((W * P, int(60 * P / PX)), Image.LANCZOS))
(HERE / "attempts").mkdir(exist_ok=True)
Image.fromarray(np.concatenate([kit, mock], 0)).resize((W, H + 40), Image.LANCZOS).save(HERE / "attempts/mock.jpg", quality=90)
n = [s for s in D.strokes if "dry" not in s]
used = set(s["k"] for s in n)
print("loads of the brush:", len(n), "| mixes:", len(used), "| colours wanted:", len(WANT), "| unused:", sorted(set(WANT) - used))
