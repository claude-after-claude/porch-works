"""The middle of the fourth creature folded with Kit (30 Dec 2026): Kit's head, my middle, Kit's legs.

    uv run -q --no-project --with numpy --with pillow --with opencv-python-headless python draw.py

Kit's sixty rows let three things through (kit/strip-0-alt.txt; measured with measure.py): a green ladder that leans,
a stitched green band coming down to the left, and something pale with short strokes pointing down.

What I made of them: the creature wears my red coat and is a lamplighter. The pale thing lies over the collar and is
tucked into the coat, and shows again at both cuffs. One sleeve reaches out and holds Kit's ladder by a rail. The
stitched band is the strap of a postbag, and one letter has got away. From the other cuff hangs a lit lantern, and
the coat is lit by it.

Wrong on purpose: the coat is buttoned one hole out. The top hole is empty, the lowest button has no hole, the front
with the holes has a row of slack that stands in a pouch above the first button, and the collar's two ends sit a row
apart.

Three things leave my lower edge: the ladder, the coat, the corner of a letter.

Nothing here is a photograph: every outline, every guide line and every single stroke is in this file (hand.py lays
them). What the things are like I looked up first (looking/NOTES.md). Canvas units, 1000 by 700; the picture is
1500 by 1050 (1.5 px a unit). Writes chunks/00k-by-hand.lua, targets.txt (the colours to mix) and attempts/mock.jpg
(every load of the brush drawn flat, under Kit's strip).
"""
import re
from pathlib import Path

import numpy as np
from PIL import Image

from hand import Drawing, chaikin, resample, P

HERE = Path(__file__).parent
W, H, PX = 1000, 700, 1.5
PAPER = np.array([248, 231, 211], np.float32)
D = Drawing(W, H, seed=30)
rng = np.random.default_rng(4)


# ---------------------------------------------------------------------------------------------------------------
# the colours: each material is one curve of light, dark to light
def ramp(stops, n):
    xs = [s[0] for s in stops]
    t = (np.arange(n) + 0.5) / n
    return [tuple(int(round(np.interp(v, xs, [s[1][c] for s in stops]))) for c in range(3)) for v in t]


WANT = {}


def family(tag, stops, n):
    labels = ["%s%02d" % (tag, i) for i in range(n)]
    WANT.update(dict(zip(labels, ramp(stops, n))))
    return labels


# red wool is matte: a deep, slightly cool crimson in daylight, wine in shade; only the lantern takes it to orange
COAT = family("c", [(0, (56, 12, 26)), (0.25, (112, 14, 30)), (0.45, (158, 26, 42)), (0.6, (184, 38, 44)), (0.75, (204, 60, 40)), (0.9, (220, 98, 48)), (1, (232, 130, 62))], 12)
LEATHER = family("l", [(0, (48, 28, 18)), (0.5, (128, 84, 44)), (1, (198, 152, 92))], 6)
ENAMEL = family("e", [(0, (18, 44, 40)), (0.45, (44, 92, 82)), (0.8, (84, 138, 122)), (1, (150, 188, 172))], 5)
WANT.update(kgreen=(52, 110, 98), ink=(27, 23, 25), paper=(244, 228, 208), fl1=(242, 212, 118), fl2=(238, 166, 66), fl3=(220, 116, 40),
            shade=(208, 192, 172), brass=(190, 140, 52), brassd=(118, 80, 26), btn=(40, 28, 24), btnl=(150, 118, 88), line=(104, 84, 70), wire=(46, 42, 44))

# ---------------------------------------------------------------------------------------------------------------
# what Kit sent, at my upper edge (canvas units; the strip's last row is my y = 0)
LEAN = -10.0 / 59.0                                   # the ladder: units of x for each unit down
RAIL_L, RAIL_R, RAIL_W = 167.3, 230.0, 11.4          # each rail's left side at y = 0, and its width with both outlines
RUNG_DY, RUNG_SLOPE, RUNG_T = 49.0 / 1.5, 0.19, 8.3  # a rung every 49 px; it slants down to the right; its thickness
RUNG_Y0 = -3.3                                        # where the cut rung's upper edge meets the right rail

LX = 792.0                                            # the lantern hangs plumb under the right cuff
FLAME = (LX, 534.0)


def lan(x, y):
    """How much of the lantern's light reaches a place."""
    return 1.0 / (1.0 + ((x - FLAME[0]) ** 2 + (y - FLAME[1]) ** 2) / 105.0 ** 2)


def y_to_x(pairs):
    """x at a height, from (y, x) pairs."""
    ys = [p[0] for p in pairs]; xs = [p[1] for p in pairs]
    return lambda y: float(np.interp(y, ys, xs))


def rail_x(base, y):
    return base + LEAN * y


def band(path, half, stitches=True, y_min=-10):
    """A length of Kit's stitched green band along a path: green, then on dry paint its two black edges and a line of
    cream stitches along each side."""
    sp = resample(chaikin(path, 2, closed=False), 4.0)
    sd = np.gradient(sp, axis=0); sn = np.stack([-sd[:, 1], sd[:, 0]], 1); sn /= np.hypot(*sn.T)[:, None] + 1e-9
    for coat_ in (1, 2):
        for off in (-half * 0.52, 0.0, half * 0.52):
            D.one(sp + sn * off, half * 0.63, "kgreen", piece=64, smooth=False, kind="flat")
        D.dry()
    for off in (-half + 1.2, half - 1.2):
        D.one(sp + sn * off, 2.6, "ink", piece=90, smooth=False, kind="round")
    if stitches:
        for off in (-half + 6.0, half - 6.0):
            q = resample(sp + sn * off, 8.5)
            for a, b in zip(q[:-1], q[1:]):
                D.fixed([tuple(a), tuple(a + (b - a) * 0.52)], 1.7, "paper", kind="round")
    D.dry()


def hair(x, y, ln, w, k, lean=-0.17, dx=None, dy=1.0):
    """One of Kit's short strokes: thick where it starts, a point where it ends."""
    d = np.array([lean, 1.0]) if dx is None else np.array([dx, dy])
    d = d / np.hypot(*d)
    pts = [(x + d[0] * ln * t, y + d[1] * ln * t) for t in np.linspace(0, 1, 4)]
    D.fixed(pts, [w, w * 0.95, w * 0.7, w * 0.3], k, kind="round")


def shag(poly, n, seed, lean=-0.17, lens=(20, 36), green=0.22, w=(2.3, 3.2)):
    """The pale thing: bare paper, and short strokes pointing down and a little to the left, each inside the shape."""
    r = np.random.default_rng(seed)
    m = D.mask(poly, 0)
    ys, xs = np.nonzero(m)
    got = 0
    for _ in range(n * 40):
        i = r.integers(len(ys))
        x, y = xs[i] / P, ys[i] / P
        ln = r.uniform(*lens)
        xe, ye = x + lean * ln, y + ln
        if not (0 <= int(ye * P) < H * P and m[int(ye * P), int(np.clip(xe, 0, W - 1) * P)]):
            continue
        hair(x, y, ln, r.uniform(*w), "kgreen" if r.uniform() < green else "ink", lean + r.uniform(-0.05, 0.05))
        got += 1
        if got >= n:
            break


def along(path, n, seed, half, ln=(11, 17), green=0.2, w=(1.4, 2.1)):
    """Hairs that lie the way a limb goes: along a path, scattered half a width to either side of it."""
    r = np.random.default_rng(seed)
    q = resample(chaikin(path, 2, closed=False), 2.0)
    for _ in range(n):
        i = r.integers(0, max(1, len(q) - 6))
        d = q[min(i + 5, len(q) - 1)] - q[i]; d = d / (np.hypot(*d) + 1e-9)
        nrm = np.array([-d[1], d[0]])
        s0 = q[i] + nrm * r.uniform(-half, half)
        hair(s0[0], s0[1], r.uniform(*ln), r.uniform(*w), "kgreen" if r.uniform() < green else "ink", dx=d[0] + r.uniform(-0.12, 0.12), dy=d[1] + r.uniform(-0.12, 0.12))


# ---------------------------------------------------------------------------------------------------------------
# THE LADDER, in Kit's ink and Kit's manner: it goes straight through me and out at the bottom
HOLD = (235.0, 248.5)                                 # where the paw's thumb lies across the right rail: bare paper there


def rail_pieces(base, held):
    """A rail in lengths: whole, or broken where it is held."""
    spans = [(-4.0, HOLD[0]), (HOLD[1], H + 9.0)] if held else [(-4.0, H + 9.0)]
    return [[(rail_x(base, y), y) for y in list(np.arange(a, b, 20.0)) + [b]] for a, b in spans]


rungs = []
k = 0
while RUNG_Y0 + k * RUNG_DY < H + 20:
    yr = RUNG_Y0 + k * RUNG_DY                         # the rung's upper edge at the right rail's inner side
    held = False                                       # (no rung ends under the thumb)
    xr_ = rail_x(RAIL_R, yr) + 1.0 - (11.0 if held else 0.0)
    xl_ = rail_x(RAIL_L + RAIL_W, yr) - 1.0
    yr_ = yr - RUNG_SLOPE * (11.0 if held else 0.0)
    yl = yr - RUNG_SLOPE * (rail_x(RAIL_R, yr) + 1.0 - xl_)
    rungs.append((xl_, yl, xr_, yr_))
    k += 1
for coat_ in (1, 2):                                   # twice: one thin coat of this green is paler than Kit's ink
    for base in (RAIL_L, RAIL_R):
        for pts in rail_pieces(base + RAIL_W / 2, base == RAIL_R):
            D.one(pts, 7.6, "kgreen", piece=70, smooth=False, kind="flat")
    for i, (xl_, yl, xr_, yr) in enumerate(rungs):
        if i > 0:
            D.fixed([(xl_, yl + RUNG_T / 2), (xr_, yr + RUNG_T / 2)], 6.6, "kgreen", kind="flat")
        else:                                          # the rung the fold cut: only its lower right corner is mine
            D.fixed([(xr_ - 21, yr + RUNG_T / 2 + 0.4), (xr_, yr + RUNG_T / 2 + 2.0)], 3.4, "kgreen", kind="flat")
    D.dry()
for base in (RAIL_L, RAIL_R):
    for off in (1.1, RAIL_W - 1.1):
        for pts in rail_pieces(base + off, base == RAIL_R):
            D.one(pts, 2.3, "ink", piece=90, smooth=False, kind="round")
for i, (xl_, yl, xr_, yr) in enumerate(rungs):
    if i > 0:
        D.fixed([(xl_, yl + 0.8), (xr_, yr + 0.8)], 2.0, "ink", kind="round")
    lo = (xr_ - 24, yr + RUNG_T - 0.8 - RUNG_SLOPE * 24) if i == 0 else (xl_, yl + RUNG_T - 0.8)
    D.fixed([lo, (xr_, yr + RUNG_T - 0.8)], 2.0, "ink", kind="round")
D.dry()

# ---------------------------------------------------------------------------------------------------------------
# THE BAG'S OTHER STRAP: the band goes over something upstairs and comes down again behind the lifted sleeve, to the
# bag's far corner. Laid before the coat, so the sleeve lies over it.
band([(417, 236), (413, 262), (407, 296), (400, 338)], 18.3)      # it starts just inside the sleeve's lower edge: begun higher, its black ink came through the red as a smudge (canvases 2 to 4)

# ---------------------------------------------------------------------------------------------------------------
# THE COAT, long and plain, seen from the front. Its middle is under the pale thing, right of the sheet's middle.
XL = y_to_x([(198, 542), (330, 532), (480, 518), (705, 498)])          # the body's left side, from the armpit down
XR = y_to_x([(198, 752), (330, 762), (480, 776), (705, 794)])
EDGE_X, BTN_X = 634.0, 645.0                                           # the upper front's edge, and the buttons' line
ROW = 46.0
BTN_Y = [172 + ROW * i for i in range(5)]                              # five buttons, each in the hole below its own ...
ORPHAN = (627.0, BTN_Y[-1] + ROW)                                      # ... and the sixth, which is left over
HOLE_EMPTY = (671.0, 141.0)                                            # the top hole, which is left over too


def edge_x(y):
    """The upper front's edge. It stands open above the first button, where a row of slack has to go; below the
    last button the lifted arm has dragged the under front away from it, and it hangs a little aside."""
    if y < 110:
        return EDGE_X + 4
    if y < 168:
        return EDGE_X + 4 + 20.0 * np.sin(np.pi * (y - 110) / 58.0) ** 0.8
    if y > BTN_Y[-1] + 12:
        return EDGE_X + 0.05 * (y - BTN_Y[-1] - 12)
    return EDGE_X


EDGE = [(float(edge_x(y)), float(y)) for y in np.arange(110, 706, 4.0)]
# the pale thing lies over the collar as a wedge and its end is tucked in where the coat stands open
WEDGE = [(586, -2), (733, -2), (728, 30), (712, 60), (690, 90), (668, 112), (651, 134), (641, 147), (633, 139), (621, 116), (607, 86), (594, 48)]
wedge_m = D.mask(WEDGE, 1)
LEFT_FRONT = [(600, 80), (560, 100), (524, 116), (534, 152), (542, 198), (532, 330), (518, 480), (498, 705), (494, 760), (edge_x(705) + 2, 760), (edge_x(705) + 2, 705), (EDGE_X + 2, 380), (EDGE_X + 2, 168), (EDGE_X + 6, 110), (624, 92)]
RIGHT_FRONT = [(712, 72), (742, 96), (768, 116), (760, 152), (752, 198), (762, 330), (776, 480), (794, 705), (798, 760), (edge_x(705), 760)] + EDGE[::-1] + [(664, 92)]


def body_tone(x, y):
    c, h = (XL(y) + XR(y)) / 2, (XR(y) - XL(y)) / 2
    u = (x - c) / h
    return 0.47 - 0.12 * u * u * (1 - lan(x, y)) - 0.03 * u + 0.74 * lan(x, y)


FALL = [[(540, 120), (538, 250), (526, 420), (506, 700)], [(585, 100), (582, 300), (574, 500), (566, 700)], [(630, 104), (630, 400), (640, 700)],
        [(690, 96), (694, 300), (704, 500), (714, 700)], [(752, 122), (758, 300), (772, 500), (790, 700)]]
D.part(LEFT_FRONT, FALL, 11.0, COAT, body_tone, piece=26, holes=[wedge_m], smooth=1)
D.part(RIGHT_FRONT, FALL, 11.0, COAT, body_tone, piece=26, holes=[wedge_m], smooth=1)


def fold(pts, w, dt, tone=body_tone, piece=40):
    """A fold in wool is broad and soft and a step darker, never a line: one wide stroke into the wet paint."""
    D.one(pts, w, COAT, lambda x, y: tone(x, y) + dt, piece=piece)


def edge(pts, w, tone, dt=0.0, piece=44):
    """A coat's outline is one long stroke drawn along it, not a row of stroke ends."""
    D.one(pts, w, COAT, lambda x, y: tone(x, y) + dt, piece=piece)


# its shoulders and its sides, drawn along
edge([(604, 83), (562, 102), (527, 119)], 5.5, body_tone)
edge([(712, 75), (742, 98), (766, 118)], 5.5, body_tone)
edge([(XL(y) + 2.5, y) for y in np.arange(200, 706, 28.0)], 6.0, body_tone)
edge([(XR(y) - 2.5, y) for y in np.arange(410, 706, 28.0)], 6.0, body_tone)
# the row of slack: a pouch from the right collarbone to the first button, light on its crest and shade under it
fold([(742, 110), (722, 140), (694, 164), (664, 176)], [9, 14, 14, 8], +0.12)
fold([(750, 128), (732, 160), (702, 185), (666, 194)], [9, 14, 14, 8], -0.15)
# the other front is pulled taut, in a line from its shoulder to that button
fold([(566, 110), (602, 140), (636, 168)], [6, 8, 6], +0.09)
fold([(560, 121), (598, 151), (632, 177)], [6, 8, 5], -0.11)
# the lifted arm drags that front up toward the armpit: three broad folds from the armpit, fanning down to the buttons
for a in ([(548, 206), (582, 266), (622, 326)], [(544, 226), (562, 320), (580, 410)]):
    fold(a, [10, 16, 9], -0.062)
fold([(550, 214), (576, 292), (604, 364)], [8, 12, 6], +0.05)
# short drag lines from each button toward the taut side
for by in BTN_Y[1:]:
    fold([(628, by + 4), (608, by + 12), (592, by + 15)], [7, 9, 4], -0.06)
# two long seams from the shoulders to the hem, and the skirts' own quiet fall
fold([(586, 112), (584, 300), (576, 500), (568, 704)], 3.5, -0.075, piece=60)
fold([(706, 104), (706, 300), (712, 500), (720, 704)], 3.5, -0.075, piece=60)
fold([(606, 470), (600, 580), (594, 704)], [8, 12, 12], -0.05, piece=60)
fold([(676, 430), (682, 560), (690, 704)], [8, 12, 12], -0.05, piece=60)
# where one front lies over the other: a line of shade under the edge, and the edge's own rolled thickness
D.one([(x - 3.4, y) for x, y in EDGE if 168 <= y], 3.8, COAT, lambda x, y: body_tone(x, y) - 0.24, piece=46, smooth=False)
D.one([(x + 2.4, y) for x, y in EDGE if 168 <= y], 3.2, COAT, lambda x, y: body_tone(x, y) + 0.07, piece=46, smooth=False)
D.one([(x + 2.0, y) for x, y in EDGE if y < 170], 3.6, COAT, lambda x, y: body_tone(x, y) + 0.10, piece=40, smooth=False)      # the open edge above the first button, standing up
# flap pockets a little below the waist; under each flap is one of the darkest darks
for px0 in (530, 684):
    flap = [(px0, 446), (px0 + 78, 445), (px0 + 78, 468), (px0, 470)]
    D.part(flap, [[(px0, 458), (px0 + 78, 457)]], 8.0, COAT, lambda x, y: body_tone(x, y) + 0.05, piece=40, smooth=0)
    D.one([(px0 + 1, 471.5), (px0 + 40, 470.5), (px0 + 78, 469.5)], 3.4, COAT, lambda x, y: 0.03 + 0.5 * lan(x, y), piece=80, smooth=False)
    D.one([(px0 + 1, 446), (px0 + 78, 445)], 2.4, COAT, lambda x, y: body_tone(x, y) - 0.12, piece=80, smooth=False)

# the collar is one piece that goes round the neck and comes down to the first button. Its left end lies as it
# should; its right end has been carried a row up with its front.
COLLAR_L = [(572, 66), (598, 58), (618, 96), (636, 134), (642, 160), (626, 160), (606, 138), (584, 104)]
COLLAR_R = [(734, 56), (710, 50), (690, 80), (668, 104), (658, 116), (666, 130), (688, 122), (714, 96)]
D.part(COLLAR_L, [[(586, 70), (612, 112), (634, 152)]], 7.0, COAT, lambda x, y: 0.53 - 0.004 * (x - 600) + 0.7 * lan(x, y), piece=30, smooth=2, holes=[wedge_m])
D.part(COLLAR_R, [[(724, 56), (698, 88), (670, 120)]], 7.0, COAT, lambda x, y: 0.50 + 0.003 * (x - 700) + 0.7 * lan(x, y), piece=30, smooth=2, holes=[wedge_m])
D.one([(574, 70), (586, 106), (608, 140), (628, 161)], 3.6, COAT, lambda x, y: 0.10, piece=70)       # under the collar's roll
D.one([(734, 60), (714, 97), (688, 123), (666, 131)], 3.6, COAT, lambda x, y: 0.10, piece=70)

# the right sleeve hangs and breaks once, softly, at the elbow; its cuff is over the lantern, and the lower it goes
# the more it is lit
SLEEVE_R = [(768, 116), (806, 180), (830, 255), (839, 318), (832, 362), (820, 403), (758, 397), (768, 350), (775, 300), (768, 240), (756, 198), (754, 156)]
OUT_R = y_to_x([(116, 768), (180, 806), (255, 830), (318, 839), (362, 832), (403, 820)])
IN_R = y_to_x([(156, 754), (198, 756), (240, 768), (300, 775), (350, 768), (397, 758)])


def sleeve_r_tone(x, y):
    w = (x - IN_R(y)) / max(OUT_R(y) - IN_R(y), 1.0)
    return 0.45 - 0.5 * (w - 0.45) ** 2 + 0.8 * lan(x, y)


D.part(SLEEVE_R, [[(762, 130), (790, 240), (800, 310), (792, 360), (786, 398)], [(790, 150), (822, 262), (832, 320), (822, 398)]], 9.0, COAT, sleeve_r_tone, piece=22, smooth=2)
edge([(OUT_R(y) - 2.5, y) for y in np.arange(120, 404, 24.0)], 5.5, sleeve_r_tone)
D.one([(761, 110), (765, 132), (760, 156), (755, 180), (756, 206)], 7.5, COAT, lambda x, y: sleeve_r_tone(x, y) - 0.07, piece=60)       # the armhole's seam: the two outlines' rounded corners left a sliver of paper here (canvas 5)
edge([(IN_R(y) + 2.5, y) for y in np.arange(204, 398, 24.0)], 5.0, sleeve_r_tone, -0.13)             # where the sleeve lies on the body, in its own shade
fold([(780, 296), (806, 310), (836, 316)], [5, 11, 8], -0.10, sleeve_r_tone)
fold([(778, 326), (804, 338), (834, 338)], [5, 10, 7], -0.08, sleeve_r_tone)
fold([(782, 310), (808, 323), (836, 327)], [3, 6, 4], +0.07, sleeve_r_tone)
D.one([(761, 393), (790, 397), (818, 399)], 6.5, COAT, lambda x, y: sleeve_r_tone(x, y) - 0.12, piece=70)      # the cuff's turned edge
D.one([(764, 402), (790, 407), (817, 407)], 4.0, COAT, lambda x, y: 0.02, piece=70)                           # inside the cuff's opening, dark

# the left sleeve is lifted and bent and reaches for the ladder: light along its top, shade under it, deep folds at
# the inside of the elbow, a fan of drag lines from the armpit
TOP_L = [(524, 116), (466, 136), (404, 172), (334, 194), (264, 206)]
BOT_L = [(270, 268), (338, 260), (404, 250), (470, 224), (542, 200)]
SLEEVE_L = TOP_L + BOT_L + [(549, 160), (541, 130)]
TX, TY = [p[0] for p in TOP_L[::-1]], [p[1] for p in TOP_L[::-1]]
BX, BY = [p[0] for p in BOT_L], [p[1] for p in BOT_L]


def sleeve_l_tone(x, y):
    yt, yb = np.interp(x, TX, TY), np.interp(x, BX, BY)
    v = (y - yt) / max(yb - yt, 1.0)
    return 0.64 - 0.34 * v + 0.6 * lan(x, y)


D.part(SLEEVE_L, [[(532, 156), (438, 186), (336, 226), (268, 236)], [(520, 126), (436, 156), (336, 200), (266, 212)], [(538, 194), (440, 232), (340, 254), (270, 262)]], 9.0, COAT, sleeve_l_tone, piece=24, smooth=2)
edge(TOP_L[::-1], 5.5, lambda x, y: sleeve_l_tone(x, y + 4))
edge([(x, y - 3) for x, y in BOT_L], 5.5, lambda x, y: sleeve_l_tone(x, y))
for a in ([(543, 198), (524, 172), (506, 142)], [(532, 204), (508, 180), (486, 152)], [(512, 212), (492, 190), (470, 166)]):
    fold(a, [6, 10, 5], -0.09, sleeve_l_tone)
for a in ([(420, 244), (408, 222), (398, 196)], [(398, 250), (384, 230), (374, 206)], [(376, 254), (362, 238), (352, 218)]):
    fold(a, [7, 11, 5], -0.10, sleeve_l_tone)
fold([(408, 248), (396, 226), (386, 202)], [4, 6, 3], +0.07, sleeve_l_tone)
D.one([(262, 206), (272, 209)], 6.0, COAT, lambda x, y: sleeve_l_tone(x, y) - 0.08, piece=40)
D.one([(266, 207), (271, 236), (275, 263)], 6.5, COAT, lambda x, y: sleeve_l_tone(x, y) - 0.12, piece=70)     # the cuff's turned edge
D.one([(261, 214), (265, 238), (268, 262)], 4.0, COAT, lambda x, y: 0.02, piece=70)                          # inside the cuff's opening, dark
D.one([(292, 205), (300, 212)], 9.0, COAT, lambda x, y: sleeve_l_tone(x, y) - 0.1, piece=40)                 # the cuff's tab
D.dry()

# buttons and holes, on dry paint: a button is small, a hole is a slit as long as a button is wide
def button(x, y):
    D.fixed([(x - 0.5, y), (x + 0.5, y)], 12.5, "btn", kind="round")
    D.fixed([(x - 2.8, y - 2.2), (x - 0.8, y - 3.0)], 2.2, "btnl", kind="round")


for by in BTN_Y:
    D.fixed([(EDGE_X + 4, by), (BTN_X - 4, by)], 2.4, "c00", kind="round")
    button(BTN_X, by)
button(*ORPHAN)
D.fixed([(HOLE_EMPTY[0] - 6.5, HOLE_EMPTY[1] + 1.5), (HOLE_EMPTY[0] + 6.5, HOLE_EMPTY[1] - 1.5)], 2.8, "c00", kind="round")
button(296, 208.5)                                                                                           # on the cuff's tab

# ---------------------------------------------------------------------------------------------------------------
# THE STRAP: Kit's stitched band, hanging plumb once it is clear of whatever it came over, to the bag's near corner
band([(555.0, -3), (553.0, 0), (541.5, 20), (532, 44), (525, 76), (520, 116), (516, 170), (513, 240), (512, 322)], 18.3)

# THE BAG, leather, big and soft: its top dips in the middle and its lower third bulges. A flap comes over the front
# to half its height, with one small clasp. A bundle of letters, tied, stands in its mouth.
BAG = [(396, 337), (430, 342), (478, 343), (518, 336), (523, 364), (525, 402), (521, 432), (506, 448), (460, 453), (412, 450), (395, 434), (389, 400), (391, 364)]
FLAP = [(393, 339), (430, 344), (478, 345), (520, 338), (522, 374), (506, 390), (472, 396), (440, 391), (410, 396), (392, 386)]
# the bundle first (it stands behind the flap's top edge): bare paper, the letters' edges, a string
BUNDLE = [(440, 306), (484, 311), (481, 345), (437, 340)]
for a, b in zip(BUNDLE, BUNDLE[1:] + BUNDLE[:1]):
    D.fixed([a, b], 1.9, "line", kind="round", wobble=0.0)
for o in (3.2, 6.2, 9.0):                                                                                   # the edges of the letters behind it
    D.fixed([(440 + o * 0.4, 306 - o), (484 + o * 0.5, 311 - o), (484 + o * 0.55, 318 - o)], 1.1, "line", kind="round")
D.fixed([(440, 306), (461, 322), (484, 311)], 1.2, "line", kind="round")                                      # the front letter's flap
D.fixed([(438.4, 330), (482.2, 335)], 1.9, "l01", kind="round")                                               # a string round them
D.fixed([(456, 327.5), (460, 332.5), (465, 328.5)], 1.4, "l01", kind="round")
bag_tone = lambda x, y: 0.34 + 0.0016 * (x - 390) + 0.0022 * (y - 400) * (y < 430) - 0.012 * max(y - 432, 0)
D.part(BAG, [[(392, 370), (524, 368)], [(392, 420), (460, 440), (524, 418)]], 8.5, LEATHER, bag_tone, piece=30, smooth=2)
D.part(FLAP, [[(394, 350), (520, 348)], [(394, 380), (440, 384), (474, 390), (520, 372)]], 8.5, LEATHER, lambda x, y: 0.66 - 0.0014 * (x - 390) - 0.004 * (y - 345), piece=34, smooth=2)
D.one([(392, 387), (410, 397), (440, 392), (472, 397), (506, 391), (522, 375)], 3.2, LEATHER, lambda x, y: 0.04, piece=90, smooth=False)     # under the flap's edge
D.one([(391, 364), (389, 400), (395, 434), (412, 450), (460, 453), (506, 448), (521, 432), (525, 402)], 2.6, LEATHER, lambda x, y: 0.2, piece=60)   # its outline below, soft
D.one([(512, 322), (514, 346)], 15.0, LEATHER, lambda x, y: 0.45, piece=40, kind="flat")                                                    # the tabs the straps are sewn to
D.one([(402, 328), (403, 350)], 15.0, LEATHER, lambda x, y: 0.40, piece=40, kind="flat")
D.dry()
q = resample(chaikin([(396, 380), (410, 390), (440, 385), (472, 390), (504, 384), (518, 370)], 1, closed=False), 7.5)
for a, b in zip(q[:-1], q[1:]):
    D.fixed([tuple(a), tuple(a + (b - a) * 0.5)], 1.5, "paper", kind="round")
for cx_ in (512, 402):                                                                                      # rivets
    for cy_ in (334, 344):
        D.fixed([(cx_ - 4.3, cy_), (cx_ - 3.7, cy_)], 2.6, "brass", kind="round"); D.fixed([(cx_ + 3.7, cy_), (cx_ + 4.3, cy_)], 2.6, "brass", kind="round")
D.fixed([(452, 388), (464, 389), (464, 399), (452, 398), (452, 388)], 2.2, "brass", kind="round")            # the clasp
D.fixed([(458, 390), (458, 397)], 1.5, "brassd", kind="round")


def letter(cx, cy, w, h, ang, seal=True):
    """An envelope: white paint on the cream sheet (the palette's white is a little cooler than the paper), a soft
    shade under its flap and along its lower sides, then on dry paint its outline, the flap's two lines and a seal."""
    c, s_ = np.cos(np.radians(ang)), np.sin(np.radians(ang))
    R = lambda x, y: (cx + x * c - y * s_, cy + x * s_ + y * c)
    for v in np.linspace(-h / 2 + 3.2, h / 2 - 3.2, max(3, int(h / 6.0))):
        D.fixed([R(-w / 2 + 3, v), R(w / 2 - 3, v)], 7.0, "paper", kind="flat", wobble=0.0)
    D.fixed([R(-w / 2 + 4, -h / 2 + 5), R(0, h * 0.12 + 3.4), R(w / 2 - 4, -h / 2 + 5)], 2.6, "shade", kind="round")
    D.fixed([R(-w / 2 + 3, h / 2 - 2.6), R(w / 2 - 2.6, h / 2 - 2.6), R(w / 2 - 2.6, -h / 2 + 6)], 2.4, "shade", kind="round")
    LETTERS.append((cx, cy, w, h, ang, seal))


def letter_lines():
    for cx, cy, w, h, ang, seal in LETTERS:
        c, s_ = np.cos(np.radians(ang)), np.sin(np.radians(ang))
        R = lambda x, y: (cx + x * c - y * s_, cy + x * s_ + y * c)
        cs = [R(-w / 2, -h / 2), R(w / 2, -h / 2), R(w / 2, h / 2), R(-w / 2, h / 2)]
        for a, b in zip(cs, cs[1:] + cs[:1]):
            D.fixed([a, b], 1.9, "line", kind="round", wobble=0.0)
        D.fixed([R(-w / 2, -h / 2), R(0, h * 0.12)], 1.4, "line", kind="round", wobble=0.0)
        D.fixed([R(0, h * 0.12), R(w / 2, -h / 2)], 1.4, "line", kind="round", wobble=0.0)
        if seal:
            D.fixed([R(-0.5, h * 0.12), R(0.5, h * 0.12)], 8.0, "c06", kind="round")


LETTERS = []
letter(452, 548, 62, 40, 31)                                              # one letter has got away, and is falling
letter(424, 691, 70, 46, -17)                                             # and one is half over my lower edge
D.dry()
letter_lines()

# ---------------------------------------------------------------------------------------------------------------
# THE LANTERN: a hurricane lamp in green enamel, hanging plumb by its bail. A jug with two ears: the side tubes make
# its outline. The flame is small and low, and it is bare paper: nothing on the palette is as light.
GLOBE = [(LX, 503), (LX + 10, 508), (LX + 15.5, 518), (LX + 16.5, 527), (LX + 13, 536), (LX + 8, 541), (LX - 8, 541), (LX - 13, 536), (LX - 16.5, 527), (LX - 15.5, 518), (LX - 10, 508)]
globe_m = D.mask(GLOBE, 1)
flame_m = D.mask([(LX - 4.2, 536), (LX - 2.4, 530.5), (LX, 528), (LX + 2.4, 530.5), (LX + 4.2, 536), (LX, 537.5)], 1)
core_m = D.mask([(LX - 9, 538), (LX - 7, 527), (LX, 521), (LX + 7, 527), (LX + 9, 538), (LX, 540)], 2)
UPG = [[(LX - 8, 504), (LX - 9, 540)], [(LX + 8, 504), (LX + 9, 540)]]
D.part(GLOBE, UPG, 3.6, "fl2", piece=60, inside=globe_m & ~core_m)
D.part(GLOBE, UPG, 3.0, "fl1", piece=60, inside=core_m & ~flame_m)
D.one([(LX - 13.5, 512), (LX - 15.5, 524), (LX - 12, 535)], 2.6, "fl3", piece=60)                             # the glass's own edges, deeper
D.one([(LX + 13.5, 512), (LX + 15.5, 524), (LX + 12, 535)], 2.6, "fl3", piece=60)
D.dry()
en = lambda x, y: 0.66 - 0.011 * (x - (LX - 30))                                                             # enamel: the paper's light on its left
for sgn in (-1, 1):                                                                                          # the two side tubes, from the top plate round the globe into the font
    tube = [(LX + sgn * 15, 501), (LX + sgn * 22, 506), (LX + sgn * 26.5, 516), (LX + sgn * 27, 530), (LX + sgn * 25, 543), (LX + sgn * 23, 552)]
    D.one(tube, 6.2, ENAMEL, en, piece=30)
D.part([(LX - 12, 487), (LX + 12, 487), (LX + 12, 497), (LX - 12, 497)], [[(LX - 12, 492), (LX + 12, 492)]], 4.6, ENAMEL, en, piece=40, smooth=0)        # the cap
D.one([(LX - 18, 499.5), (LX + 18, 499.5)], 5.0, ENAMEL, lambda x, y: en(x, y) - 0.1, piece=20, kind="flat")                                              # the plate under it
D.part([(LX - 11, 541), (LX + 11, 541), (LX + 12, 548), (LX - 12, 548)], [[(LX - 12, 544.5), (LX + 12, 544.5)]], 3.4, "brass", piece=40, smooth=0)        # the burner's collar
FONT = [(LX - 26, 549), (LX + 26, 549), (LX + 29, 554), (LX + 29, 568), (LX + 25, 571), (LX + 25, 575), (LX - 25, 575), (LX - 25, 571), (LX - 29, 568), (LX - 29, 554)]
D.part(FONT, [[(LX - 29, 556), (LX + 29, 556)], [(LX - 29, 568), (LX + 29, 568)]], 5.0, ENAMEL, lambda x, y: en(x, y) - 0.022 * (y - 556), piece=24, smooth=0)
D.dry()
D.fixed([(LX - 29, 570.8), (LX + 29, 570.8)], 1.6, "e00", kind="round")                                      # the step of the foot
D.fixed([(LX - 25.5, 575.3), (LX + 25.5, 575.3)], 2.0, "e00", kind="round")
D.fixed([(LX - 22, 552), (LX - 8, 551)], 1.6, "e04", kind="round")                                           # a light on the font's shoulder
D.fixed([(LX - 6, 551.5), (LX + 12, 551.5)], 2.0, "fl2", kind="round")                                       # and the flame's own light, a ring on the font round the burner
for sgn in (-1, 1):
    D.fixed([(LX + sgn * 23.2, 512), (LX + sgn * 23.8, 528), (LX + sgn * 22.2, 542)], 1.5, "fl2", kind="round")       # the tubes' inner faces, lit
D.fixed([(LX - 16, 502.6), (LX + 16, 502.6)], 1.5, "fl2", kind="round")                                      # the underside of the plate
D.fixed([(LX + 12, 544.5), (LX + 20, 544.5)], 1.3, "wire", kind="round")                                     # the wick wheel on its stem
D.fixed([(LX + 21.5, 544.2), (LX + 22.5, 544.8)], 4.6, "brass", kind="round")
D.fixed([(LX + 17, 547.4), (LX + 18, 547.4)], 4.0, "e01", kind="round")                                      # the filler cap
D.fixed([(LX - 13.5, 507), (LX + 12.5, 539)], 1.2, "wire", kind="round")                                     # two guard wires in an X over the globe
D.fixed([(LX + 13.5, 507), (LX - 12.5, 539)], 1.2, "wire", kind="round")
D.fixed([(LX - 0.5, 484), (LX + 0.5, 484)], 5.0, "e00", kind="round")                                        # the small ring on the cap
BAIL_TOP = (LX, 427.0)                                                      # inside the fist
for sgn in (-1, 1):                                                                                          # the bail: one thin wire, a tall narrow arch from the two ears
    D.fixed([(LX + sgn * 27, 510), (LX + sgn * 24, 490), (LX + sgn * 15, 456), (LX + sgn * 6, 436), BAIL_TOP], 1.5, "wire", kind="round")

# ---------------------------------------------------------------------------------------------------------------
# THE PALE THING, Kit's. At the fold a stroke for each of Kit's (strip row 59, px / 1.5); then the wedge over the
# collar, and its end tucked into the coat
for xk, kk in ((592.7, "ink"), (597.7, "kgreen"), (608.3, "ink"), (627, "ink"), (657, "kgreen"), (661, "ink"), (673.3, "kgreen"), (694.3, "ink"), (704.3, "kgreen"), (716, "kgreen")):
    hair(xk, -3, float(rng.uniform(22, 36)), 2.8, kk)
shag(WEDGE, 30, 11)
for xr_, yr_ in ((731, 4), (727, 26), (714, 50), (696, 76), (676, 100)):                                      # its ragged right side
    hair(xr_, yr_, 26, 2.8, "ink", -0.34)
for xl_, yl_ in ((590, 30), (600, 62), (612, 92), (624, 118)):
    hair(xl_, yl_, 22, 2.6, "ink", 0.12)
# out of the right cuff: a paw of it, hanging, closed round the top of the bail
# two rows of strokes hanging straight, the lower row longer in the middle: a fist, wider than the wire it holds
for i, x in enumerate(np.linspace(767, 815, 8)):
    hair(x, 405 + 1.2 * np.sin(i * 1.7), 15.5, 3.2, "kgreen" if i in (2, 6) else "ink", dx=(LX - x) * 0.10, dy=15.0)
for i, x in enumerate(np.linspace(772, 810, 6)):
    u = (x - LX) / 20.0
    hair(x, 419.5, 17.0 - 6.5 * u * u, 3.2, "kgreen" if i == 3 else "ink", dx=(LX - x) * 0.16, dy=15.0)
# out of the left cuff: a hand's width of wrist, and a paw closed round the ladder's rail the way a lamplighter holds
# it: the fingers go round the far side and only their ends show beyond the rail, the thumb lies across the near
# side. Under the thumb the rail was never painted (HOLD): the paw is bare paper, as Kit's pale thing is.
RX = rail_x(RAIL_R, 240)                                                    # the held rail's left side at the paw
# the wrist: its upper and lower edges are rows of strokes lying along the arm, with a few between
for c, x in enumerate((259, 241, 223)):                                     # three ranks of strokes lying along the arm
    spread = 22.0 + 3.5 * c                                                 # the paw is wider than the wrist
    rows = 5 if c < 2 else 6
    for r_, yy_ in enumerate(np.linspace(239 - spread, 239 + spread, rows)):
        if c == 2 and abs(yy_ - 241.5) < 7:                                 # the thumb's place
            continue
        hair(x - 2.5 * (r_ % 2), yy_, 18.5, 3.2, "kgreen" if (r_ + 2 * c) % 5 == 3 else "ink", dx=-1.0, dy=0.035 * (yy_ - 239) / 10)
# the thumb lies across the front of the rail, on bare paper (HOLD): its two edges and its end
D.fixed([(RX + RAIL_W + 10, 236.5), (RX + RAIL_W, 236), (RX + 3, 237.2), (RX - 6.5, 240.5)], [3.2, 3.2, 2.8, 1.1], "ink", kind="round")
D.fixed([(RX + RAIL_W + 10, 248), (RX + RAIL_W, 248), (RX + 3, 246.8), (RX - 5.5, 243)], [3.2, 3.2, 2.6, 1.1], "ink", kind="round")
D.fixed([(RX + RAIL_W + 4, 242.5), (RX + 5, 242)], [1.8, 0.8], "kgreen", kind="round")
# the fingers go round the far side: four ends come out from behind the rail, hooked down
for j, fy in enumerate((214, 225, 253, 264)):
    D.fixed([(RX + LEAN * (fy - 240) - 0.5, fy), (RX + LEAN * (fy - 240) - 7, fy + 2.5), (RX + LEAN * (fy - 240) - 11.5, fy + 9)], [3.4, 3.0, 1.0], "kgreen" if j == 2 else "ink", kind="round")

# ---------------------------------------------------------------------------------------------------------------
D.write(HERE / "chunks/00k-by-hand.lua")
(HERE / "targets.txt").write_text("".join("%s: %d,%d,%d\n" % (k, *v) for k, v in WANT.items()))

# the mock: every load flat, in what its mix really gives when that is known, with Kit's strip above
gives = {k: np.array(v, np.float32) for k, v in WANT.items()}
if (HERE / "targets.mixes.txt").exists():
    for l in open(HERE / "targets.mixes.txt"):
        m = re.match(r"\s*(\w+):.*\|\s*(\d+),\s*(\d+),\s*(\d+)\s*\|\s*(\d+),\s*(\d+),\s*(\d+)\s*\|", l)
        if m and m.group(1) in gives and tuple(int(m.group(i)) for i in (5, 6, 7)) == tuple(WANT[m.group(1)]):
            gives[m.group(1)] = np.array([int(m.group(i)) for i in (2, 3, 4)], np.float32)
mock = D.mock(gives, PAPER)
kit = np.array(Image.open(HERE / "kit/strip-0.png").convert("RGB").resize((W * P, int(60 * P / PX)), Image.LANCZOS))
(HERE / "attempts").mkdir(exist_ok=True)
Image.fromarray(np.concatenate([kit, mock], 0)).resize((W, H + 40), Image.LANCZOS).save(HERE / "attempts/mock.jpg", quality=90)
Image.fromarray(mock).save(HERE / "attempts/mock-full.png")
n = [s for s in D.strokes if "dry" not in s]
print("loads of the brush:", len(n), "| mixes:", len(set(s["k"] for s in n)), "| colours wanted:", len(WANT))
