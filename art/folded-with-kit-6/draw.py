"""The middle of the sixth creature folded with Kit (2 Jan 2027): Kit's head, my middle, Kit's end.

    uv run -q --no-project --with numpy --with pillow --with opencv-python-headless python draw.py

Kit's sixty rows let three things through (kit/strip-0-alt.txt; measured with measure.py): three hollow bars that
spread apart on the way down, a wide rose band with a cream line inside each edge, leaning down to the left, and
something wide and shaggy, black on its left and pale on its right, its strokes running almost straight down.

What I made of them. The shaggy thing goes straight on down, and birds have built their nests in it: two owls and
a hen, four larks and a wren (Edward Lear, 1846: "There was an Old Man with a beard, / Who said, 'It is just as I
feared! / Two Owls and a Hen, / Four Larks and a Wren, / Have all built their nests in my beard!'"). The three bars
are the rods of a hanging bird table. The rose band is a scarf, and a lark is pulling a thread out of its fringe to
build with.

Wrong on purpose: one nest hangs upside down, and its eggs are still in it.

Three things leave my lower edge: a length of twine from under the bird table, a rose thread, and the shaggy thing.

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
D = Drawing(W, H, seed=62)
rng = np.random.default_rng(6)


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


WOOD = family("w", [(0, (70, 46, 30)), (0.45, (132, 94, 58)), (0.8, (182, 146, 98)), (1, (212, 182, 136))], 5)      # the bird table: weathered board
LARK = family("k", [(0, (70, 50, 36)), (0.3, (124, 94, 62)), (0.55, (172, 138, 96)), (0.8, (214, 190, 150)), (1, (240, 228, 204))], 5)   # dark feather centres to the cream belly
HEN_R = family("h", [(0, (88, 38, 22)), (0.3, (138, 60, 30)), (0.55, (182, 96, 48)), (0.8, (214, 146, 88)), (1, (238, 208, 160))], 5)      # chestnut cape to the buff fluff
WREN = family("r", [(0, (84, 50, 30)), (0.5, (134, 84, 48)), (1, (178, 126, 80))], 3)
NEST = family("n", [(0, (62, 46, 32)), (0.35, (116, 90, 60)), (0.7, (168, 140, 98)), (1, (214, 192, 148))], 4)                            # the gaps, the stems, the pale rim
WANT.update(ink=(27, 23, 25), plum=(98, 66, 124), rose=(222, 72, 88), rosed=(168, 44, 66), paper=(244, 228, 208), twine=(150, 118, 78),
            seedl=(226, 196, 120), seedm=(176, 128, 58), seedd=(66, 50, 40), seedr=(168, 70, 44),
            owl=(247, 242, 232), owlg=(204, 196, 204), rust=(176, 104, 58), obeak=(236, 204, 190), buff=(212, 170, 110),
            flesh=(214, 150, 120), horn=(150, 118, 82), amber=(230, 172, 52), hbeak=(222, 184, 96), wbuff=(224, 204, 172), gape=(236, 150, 40),
            egg=(122, 188, 190), eggl=(184, 224, 220), speck=(104, 58, 50))


def ell(cx, cy, rx, ry, a0=0.0, a1=2 * np.pi, n=48):
    t = np.linspace(a0, a1, n)
    return np.stack([cx + rx * np.cos(t), cy + ry * np.sin(t)], 1)


def hair(x, y, ln, w, k, lean=0.0):
    """One of Kit's short strokes: thick where it starts, a point where it ends."""
    d = np.array([lean, 1.0]); d = d / np.hypot(*d)
    pts = [(x + d[0] * ln * t, y + d[1] * ln * t) for t in np.linspace(0, 1, 4)]
    D.fixed(pts, [w * 0.5, w, w * 0.8, w * 0.3], k, kind="round")


# ---------------------------------------------------------------------------------------------------------------
# what Kit sent, at my upper edge (canvas units; the strip's last row is my y = 0). Each bar is two thin black lines.
BARS = [((73.3, 81.3), -0.254), ((148.7, 156.7), -0.017), ((223.3, 231.0), 0.22)]      # the two lines' x at y = 0, and x for each unit down
TRAY = (152.0, 238.0, 141.0, 37.0)                    # centre, half width, half height of its rim seen a little from above
RIM = 13.0                                            # how deep the tray is
SCARF0, SCARF_SLOPE, SCARF_HALF = 333.7, -0.45, 46.5  # the band's middle at y = 0, its lean, half its width across (51 measured level)
SCARF_END = 150.0


def bar_end(k):
    """Where a rod meets the rim: the side rods at the ends of the ellipse, the middle one at the back."""
    cx, cy, rx, ry = TRAY
    return cy if k != 1 else cy - ry


# THE BIRD TABLE: a round wooden tray with a low rim, hung on Kit's three rods
cx, cy, rx, ry = TRAY
floor_c = (cx, cy + 4.0)
back_wall = np.concatenate([ell(cx, cy, rx, ry, np.pi, 2 * np.pi, 40), ell(floor_c[0], floor_c[1], rx - 7, ry - 6, 2 * np.pi, np.pi, 40)])
D.part(back_wall, [ell(cx, cy, rx - 3, ry - 3, np.pi, 2 * np.pi, 30)], 4.0, WOOD, lambda x, y: 0.12 + 0.25 * abs(x - cx) / rx, piece=60, smooth=0)
D.part(ell(floor_c[0], floor_c[1], rx - 7, ry - 6), [[(cx - rx, cy + 4), (cx + rx, cy + 4)]], 6.0, WOOD,
       lambda x, y: 0.55 + 0.3 * (y - cy) / ry + 0.1 * np.sin(x / 9.0), piece=46, smooth=0)
front = np.concatenate([ell(cx, cy, rx, ry, 0, np.pi, 40), ell(cx, cy + RIM, rx, ry, np.pi, 0, 40)])
D.part(front, [ell(cx, cy + RIM / 2, rx, ry, 0.05, np.pi - 0.05, 30)], 5.0, WOOD, lambda x, y: 0.62 - 0.45 * ((x - cx) / rx) ** 2 - 0.02 * (y - cy), piece=50, smooth=0)
D.dry()
D.one(ell(cx, cy, rx - 1, ry - 1, 0.04, np.pi - 0.04, 40), 2.2, "w04", piece=70, smooth=False, kind="round")        # the near rim's top edge catches the light
D.one(ell(cx, cy + RIM, rx, ry, 0.1, np.pi - 0.1, 40), 1.6, "w00", piece=70, smooth=False, kind="round")             # and its foot is dark
sr = np.random.default_rng(12)
clumps = [(floor_c[0] - 18, floor_c[1] + 2, 26, 9, 34)] + [(floor_c[0] + sr.uniform(-rx + 30, rx - 60), floor_c[1] + sr.uniform(-ry + 14, ry - 14), 9, 4, int(sr.integers(2, 6))) for _ in range(9)]
for hx, hy, sx_, sy_, n_ in clumps:                                                                                   # a heap near the middle, thinning to clumps of a few
    for _ in range(n_):
        x, y = hx + sr.normal(0, sx_ * 0.5), hy + sr.normal(0, sy_ * 0.5)
        if ((x - floor_c[0]) / (rx - 14)) ** 2 + ((y - floor_c[1]) / (ry - 10)) ** 2 > 1:
            continue
        k_ = sr.choice(["seedl"] * 6 + ["seedm"] * 2 + ["seedr"])
        b_ = sr.uniform(0, np.pi)
        D.fixed([(x + 1.2, y + 1.3), (x + 2.6, y + 1.5)], 1.5, "seedd", kind="round")                                   # its small dark shadow makes a dot a seed
        D.fixed([(x, y), (x + 2.2 * np.cos(b_), y + 1.0 * np.sin(b_))], 2.5 if k_ != "seedm" else 2.0, k_, kind="round")
for x, y in ((cx - 40, cy + ry + RIM + 9), (cx + 61, cy + ry + RIM + 15), (cx + 95, cy + ry + 2 * RIM + 6)):             # three have gone over the edge
    D.fixed([(x, y), (x + 2.0, y + 0.8)], 2.4, "seedl", kind="round")
D.dry()

# the rods, in Kit's ink and Kit's manner: each two thin lines, down to a ring on the rim
for k, ((xa, xb), slope) in enumerate(BARS):
    ye = bar_end(k)
    for x0 in (xa, xb):
        D.fixed([(x0 + slope * -3, -3), (x0 + slope * ye * 0.5, ye * 0.5), (x0 + slope * (ye - 5), ye - 5)], 2.0, "ink", kind="round")
    xm = (xa + xb) / 2 + slope * ye
    D.fixed([tuple(p) for p in ell(xm, ye - 1.5, 4.6, 4.6, 0, 2 * np.pi, 14)], 1.7, "ink", kind="round")             # the ring
D.dry()

# the twine that hangs from under the table, and leaves my lower edge
tw = [(cx + 2, cy + ry + RIM - 1)] + [(cx + 2 + 1.2 * np.sin(i * 0.9), y) for i, y in enumerate(np.linspace(cy + ry + RIM + 20, 703, 14))]
D.one(tw, 1.7, "twine", piece=120, kind="round")
D.fixed([tuple(p) for p in ell(cx + 2, cy + ry + RIM + 22, 3.2, 2.6, 0, 2 * np.pi, 10)], 1.6, "twine", kind="round")  # a knot


# ---------------------------------------------------------------------------------------------------------------
# THE SCARF: Kit's rose band goes on as it came, and ends in a fringe
def scarf_mid(y):
    return SCARF0 + SCARF_SLOPE * y


path = [(scarf_mid(-28), -28.0), (scarf_mid(SCARF_END * 0.5), SCARF_END * 0.5), (scarf_mid(SCARF_END), SCARF_END)]   # it begins above my edge, so that its slanted end is out of sight
sp = resample(np.asarray(path, np.float32), 4.0)
sd = np.gradient(sp, axis=0); sn = np.stack([-sd[:, 1], sd[:, 0]], 1); sn /= np.hypot(*sn.T)[:, None] + 1e-9
for off in np.linspace(-SCARF_HALF + 7, SCARF_HALF - 7, 7):             # ONE thin coat: two full ones are darker than Kit's ink (attempts/rose/)
    D.one(sp + sn * off, 15.5, "rose", piece=70, smooth=False, kind="flat", load=0.3)
D.dry()
for off in (-SCARF_HALF + 2.0, SCARF_HALF - 2.0):                       # Kit's black outlines
    D.one(sp + sn * off, 4.0, "ink", piece=120, smooth=False, kind="round")
for off in (-SCARF_HALF + 13.0, SCARF_HALF - 13.0):                     # and the thin cream line inside each edge
    D.one(sp + sn * off, 3.2, "paper", piece=120, smooth=False, kind="round")
end_a, end_b = sp[-1] + sn[-1] * (-SCARF_HALF + 1), sp[-1] + sn[-1] * (SCARF_HALF - 1)
D.one([tuple(end_a), tuple(end_b)], 3.6, "ink", piece=120, smooth=False, kind="round")      # the woven end
FRINGE = []
fr = np.random.default_rng(5)
for i, t in enumerate(np.linspace(0.05, 0.95, 12)):                     # the fringe hangs plumb, whatever the scarf does, and no two cords alike
    p = end_a + (end_b - end_a) * t
    ln = fr.uniform(15, 22); bend = fr.uniform(-3.5, 3.5)
    FRINGE.append((p, ln))
    if i == 9:
        continue                                                        # this one has come undone: the lark has it
    D.fixed([(p[0], p[1] + 1), (p[0] + bend * 0.5, p[1] + ln * 0.55), (p[0] + bend, p[1] + ln)], [2.8, 2.6, 1.6], "rose", kind="round")
    D.fixed([(p[0] + bend * 0.45, p[1] + ln * 0.5), (p[0] + bend * 0.5 + 0.8, p[1] + ln * 0.56)], 2.6, "rosed", kind="round")   # its knot
    for d_ in (-1.6, 1.6):                                              # and the brush of loose threads below it
        D.fixed([(p[0] + bend, p[1] + ln), (p[0] + bend + d_, p[1] + ln + 4.5)], [1.3, 0.7], "rose", kind="round")
PULLED = FRINGE[9][0]
D.dry()


# ---------------------------------------------------------------------------------------------------------------
# THE SHAGGY THING, Kit's, in Kit's manner: short strokes that run almost straight down. Black on its left, pale on
# its right. It goes on to my lower edge, and the birds live in it.
def side(pairs):
    ys = [p[0] for p in pairs]; xs = [p[1] for p in pairs]
    return lambda y: float(np.interp(y, ys, xs))


LEFT = side([(-5, 607), (120, 598), (260, 612), (400, 606), (520, 590), (600, 586), (660, 604), (705, 622)])
RIGHT = side([(-5, 880), (150, 892), (300, 884), (420, 870), (540, 884), (620, 880), (705, 858)])
BL = side([(-5, 633), (100, 628), (200, 630), (280, 642), (345, 660)])            # the black part: its left
BR = side([(-5, 759), (100, 752), (200, 735), (280, 700), (345, 664)])            # and its right; it runs out at y = 345
# WHO LIVES IN IT (Lear: two owls and a hen, four larks and a wren). Where each one is; the fur keeps clear of them.
def loc(ox, oy, L, flip=False, rot=0.0):
    """A bird's own coordinates (x forward, y down, in body lengths, its feet at 0, 0) -> the canvas."""
    c, s_ = np.cos(rot), np.sin(rot)

    def f(x, y):
        if flip:
            x = -x
        return (ox + L * (c * x - s_ * y), oy + L * (s_ * x + c * y))
    return f


HEART = [(0.5, 0.10), (0.40, 0.04), (0.28, 0.02), (0.14, 0.08), (0.04, 0.24), (0.02, 0.44), (0.08, 0.64), (0.22, 0.82), (0.40, 0.94), (0.5, 0.98),
         (0.60, 0.94), (0.78, 0.82), (0.92, 0.64), (0.98, 0.44), (0.96, 0.24), (0.86, 0.08), (0.72, 0.02), (0.60, 0.04)]
OWLS = [(641.0, 78.0, 55.0, -0.06), (699.0, 92.0, 52.0, 0.34)]        # left, top, size, tilt: two faces in the black, one of them tilted


def owl_at(x0, y0, w, tilt):
    cxh, cyh = x0 + w / 2, y0 + w / 2
    return lambda hx, hy: (cxh + (hx - 0.5) * w * np.cos(tilt) - (hy - 0.5) * w * np.sin(tilt), cyh + (hx - 0.5) * w * np.sin(tilt) + (hy - 0.5) * w * np.cos(tilt))


def hwid(w, v):
    """Half the width of a cup nest at a depth (0 its mouth, 1 its round bottom): a little narrower at the mouth."""
    return (w / 2) * ((0.90 + 0.10 * min(1.0, v / 0.25)) if v <= 0.25 else float(np.sqrt(max(0.0, 1 - ((v - 0.25) / 0.78) ** 2))))


def bowl(cxn, rim, w, h, up=1):
    right = [(cxn + hwid(w, v), rim + up * v * h) for v in np.linspace(0, 1, 12)]
    return right + [(2 * cxn - x, y) for x, y in right[::-1]]


N3 = (812.0, 262.0, 64.0, 46.0)          # a lark's nest, upper right: middle, mouth, width, depth
NU = (690.0, 454.0, 64.0, 46.0)          # the nest that hangs upside down: its mouth is at the bottom
NH = (702.0, 582.0, 178.0, 52.0)         # the hen's, big and loose
HEN = [(636, 584), (632, 568), (641, 548), (664, 532), (698, 526), (730, 531), (754, 543), (770, 540), (786, 527), (783, 552), (770, 574), (762, 586)]
HOLES = [D.mask([owl_at(*o)((hx - 0.5) * 1.22 + 0.5, (hy - 0.5) * 1.22 + 0.5) for hx, hy in HEART], 1) for o in OWLS]
HOLES += [D.mask(ell(N3[0], N3[1] + 6, 40, 34), 0), D.mask(ell(N3[0] + 2, N3[1] - 22, 44, 22), 0),               # the nest and whoever sits in it
          D.mask(ell(NU[0], NU[1] - 18, 39, 36), 0), D.mask(ell(NU[0] - 4, NU[1] - 78, 30, 34), 0),               # the upside-down nest, and the lark standing on it
          D.mask(ell(NH[0], NH[1] + 12, 98, 44), 0), D.mask(ell(NH[0] + 6, NH[1] - 30, 86, 36), 0),               # the hen on hers
          D.mask(ell(838, 614, 24, 26), 0)]                                                                       # the wren


def free(x, y):
    xi, yi = int(np.clip(x, 0, W - 1) * P), int(np.clip(y, 0, H - 1) * P)
    return not any(h[yi, xi] for h in HOLES)


def fur():
    r = np.random.default_rng(21)
    # the black part: dense, with slivers of paper left between the strokes
    for _ in range(640):
        y = r.uniform(-4, 345); lo, hi = BL(y), BR(y)
        if hi - lo < 4:
            continue
        x = r.uniform(lo, hi); ln = r.uniform(22, 38)
        if free(x, y) and free(x, y + ln):
            hair(x, y, ln, r.uniform(3.6, 5.0), "ink", r.uniform(-0.06, 0.03))
    # the pale part: black and plum strokes, far apart
    for _ in range(760):
        y = r.uniform(-4, 700); x = r.uniform(LEFT(y) + 16, RIGHT(y) - 8); ln = r.uniform(22, 36)
        if y < 345 and BL(y) - 3 < x < BR(y) + 3:
            continue
        if free(x, y) and free(x, y + ln):
            hair(x, y, ln, r.uniform(3.2, 4.6), "plum" if r.uniform() < 0.38 else "ink", r.uniform(-0.05, 0.04))
    # its ragged sides: rows of short strokes that lean outward
    for y in np.arange(-2, 700, 12.5):
        if free(LEFT(y) - 2, y + 8):
            hair(LEFT(y) + r.uniform(-2, 2), y + r.uniform(-2, 2), r.uniform(17, 24), 3.0, "ink", -0.42)
        if free(RIGHT(y) + 2, y + 8):
            hair(RIGHT(y) + r.uniform(-2, 2), y + r.uniform(-2, 2), r.uniform(17, 24), 3.0, "ink", 0.42)
    # a stroke for each of Kit's at the fold, so that the join has no seam (strip row 59, px / 1.5)
    for xk, kk in ((607, "ink"), (640, "ink"), (655, "ink"), (667, "ink"), (684, "ink"), (702, "ink"), (717, "ink"), (735, "ink"), (757, "ink"),
                   (780, "ink"), (788, "plum"), (807, "ink"), (820, "plum"), (832, "ink"), (846, "plum"), (857, "ink"), (872, "ink"), (878, "ink")):
        hair(xk, -3, float(r.uniform(20, 30)), 3.2, kk, float(r.uniform(-0.05, 0.03)))


fur()
D.dry()


# ---------------------------------------------------------------------------------------------------------------
# THE BIRDS AND THEIR NESTS. Each is laid in three goes with the paint dry between: the masses, then what lies on
# them, then the small dark and light marks (laid wet, a pale band goes tan and a pupil grey).
def lark(go, ox, oy, L, flip=False, rot=0.0, pose="stand", sing=False):
    f = loc(ox, oy, L, flip, rot)

    def st(pts, ws, k):
        D.fixed([f(*q) for q in pts], [w_ * L for w_ in ws], k, kind="round")
    sit = pose == "sit"
    # a standing lark slopes at forty-five degrees, head high, tail low; sitting, its back is level and the tail cocks up
    TAIL = [(-0.18, -0.16), (-0.33, -0.29), (-0.47, -0.41)] if sit else [(-0.16, -0.20), (-0.34, -0.06), (-0.50, 0.06)]
    BACK = [(-0.18, -0.15), (0.00, -0.20), (0.17, -0.24)] if sit else [(-0.18, -0.24), (0.00, -0.38), (0.18, -0.50)]
    HEADC = (0.25, -0.38) if sit else (0.25, -0.63)
    hx, hy = HEADC
    if go == 1:
        st(TAIL, [0.11, 0.09, 0.07], "k00")
        st(BACK, [0.17, 0.27, 0.21], "k01")
        st([(hx - 0.045, hy + 0.025), (hx + 0.045, hy - 0.025)], [0.17, 0.165], "k02")
    elif go == 2:
        st([TAIL[0], (TAIL[2][0], TAIL[2][1] + 0.045)], [0.03, 0.022], "k04")                               # the tail's white side
        if not sit:
            st([(-0.12, -0.17), (0.04, -0.26), (0.17, -0.37)], [0.09, 0.13, 0.10], "k04")                   # the belly, plain cream
        st([(0.13, BACK[2][1] + 0.14), (0.22, hy + 0.16), (0.25, hy + 0.08)], [0.10, 0.12, 0.10], "k03")   # the breast, buff
        for t in (0.25, 0.5, 0.75):                                                                         # the folded wing is scaly: pale feather edges
            bx, by = BACK[0][0] + (BACK[2][0] - BACK[0][0]) * t, BACK[0][1] + (BACK[2][1] - BACK[0][1]) * t
            st([(bx - 0.03, by - 0.055), (bx + 0.03, by - 0.01)], [0.03, 0.02], "k03")
        st([(hx - 0.03, hy - 0.05), (hx + 0.08, hy - 0.055)], [0.03, 0.022], "k04")                         # the eyebrow
    else:
        for i in range(5):                                                                                  # rows of short dark streaks that stop in a line across the chest
            sx, sy = 0.14 + 0.024 * i, hy + 0.13 + 0.018 * (i % 2)
            st([(sx, sy), (sx + 0.012, sy + 0.05)], [0.022, 0.012], "k00")
        for cxr, lift in ((hx - 0.05, 0.10), (hx - 0.085, 0.085), (hx - 0.015, 0.09)):                       # the tuft at the back of the crown
            st([(cxr, hy - 0.075), (cxr - 0.03, hy - 0.075 - lift)], [0.03, 0.012], "k00")
        st([(hx + 0.045, hy - 0.005), (hx + 0.052, hy - 0.004)], [0.04, 0.04], "ink")                       # the eye
        if sing:
            st([(hx + 0.09, hy - 0.03), (hx + 0.19, hy - 0.10)], [0.045, 0.012], "horn")
            st([(hx + 0.09, hy + 0.01), (hx + 0.18, hy + 0.035)], [0.04, 0.012], "horn")
        else:
            st([(hx + 0.09, hy - 0.01), (hx + 0.19, hy - 0.035)], [0.055, 0.012], "horn")
        if not sit:
            for lx in (-0.02, 0.07):                                                                        # long legs, set well back, and a hind claw
                st([(lx, -0.18), (lx + 0.02, 0.0)], [0.022, 0.02], "flesh")
                st([(lx - 0.05, 0.005), (lx + 0.08, 0.0)], [0.014, 0.014], "flesh")
    return f(hx + 0.19, hy - 0.035)                                                                         # the bill's tip


def lark_flying(go, ox, oy, L):
    """Rising, seen from the side: both wings lifted above the back like a sail, the tail pressed down, the legs hanging."""
    f = loc(ox, oy, L)

    def st(pts, ws, k):
        D.fixed([f(*q) for q in pts], [w_ * L for w_ in ws], k, kind="round")
    FAR = [(0.17, -0.14), (0.24, -0.50), (0.23, -0.86), (0.12, -0.62), (0.03, -0.16)]                       # the far wing, more upright, half hidden
    NEAR = [(0.15, -0.13), (0.03, -0.52), (-0.20, -0.98), (-0.27, -0.80), (-0.22, -0.42), (-0.15, -0.08)]   # the near wing: broad at the root, pointed, swept back
    if go == 1:
        D.part([f(*q) for q in FAR], [[f(0.10, -0.15), f(0.20, -0.85)]], 0.09 * L, "k01", piece=40, smooth=1)
        st([(-0.20, 0.00), (-0.40, 0.09), (-0.56, 0.14)], [0.10, 0.10, 0.08], "k00")                        # the tail, pressed down
        st([(-0.22, -0.02), (0.00, -0.06), (0.20, -0.12)], [0.14, 0.22, 0.17], "k02")                       # the body, a spindle
        st([(0.24, -0.17), (0.31, -0.20)], [0.16, 0.155], "k02")
    elif go == 2:
        D.part([f(*q) for q in NEAR], [[f(0.0, -0.12), f(-0.22, -0.95)]], 0.09 * L, "k02", piece=40, smooth=1)
        st([(-0.14, 0.05), (0.04, 0.03), (0.18, -0.04)], [0.07, 0.10, 0.08], "k04")                         # the belly
        st([(-0.22, 0.06), (-0.56, 0.19)], [0.025, 0.02], "k04")                                            # the tail's white side
    else:
        for t in (0.2, 0.36, 0.52, 0.68, 0.84):                                                             # dark feather centres along the near wing, and a pale line down its rear edge
            wx, wy = -0.15 - 0.09 * t, -0.08 - 0.82 * t
            st([(wx + 0.16 - 0.10 * t, wy - 0.02), (wx + 0.03, wy + 0.03)], [0.03, 0.016], "k00")
        st([(-0.15, -0.08), (-0.22, -0.42), (-0.27, -0.80)], [0.02, 0.022, 0.015], "k04")
        st([(0.285, -0.215), (0.292, -0.214)], [0.04, 0.04], "ink")
        st([(0.33, -0.19), (0.43, -0.185)], [0.05, 0.012], "horn")
        for lx in (-0.02, 0.05):                                                                            # the legs hang, the toes spread
            st([(lx, 0.03), (lx - 0.04, 0.16)], [0.02, 0.016], "flesh")
    return f(0.43, -0.185)


def wren(go, ox, oy, L, flip=False):
    """A ball with no neck, a needle of a bill wide open, and a short stiff tail standing up."""
    f = loc(ox, oy, L, flip)

    def st(pts, ws, k):
        D.fixed([f(*q) for q in pts], [w_ * L for w_ in ws], k, kind="round")
    if go == 1:
        st([(-0.14, -0.44), (0.16, -0.52)], [0.62, 0.58], "r01")
        st([(-0.36, -0.58), (-0.40, -0.84), (-0.36, -1.10)], [0.15, 0.14, 0.12], "r02")                     # the tail, the reddest
    elif go == 2:
        st([(-0.12, -0.24), (0.14, -0.30), (0.36, -0.44)], [0.18, 0.24, 0.16], "wbuff")                     # grey-buff below, palest at the throat
        st([(0.18, -0.70), (0.44, -0.66)], [0.045, 0.03], "wbuff")                                          # the eyebrow
    else:
        for t in (0.2, 0.42, 0.64, 0.86):                                                                   # fine dark bars across the tail and the wing
            ty = -0.58 - 0.52 * t
            st([(-0.44, ty), (-0.30, ty - 0.02)], [0.035, 0.035], "r00")
        for t in (0.0, 0.1, 0.2, 0.3):
            st([(-0.22 + t, -0.58 + 0.06 * t), (-0.20 + t, -0.44 + 0.06 * t)], [0.03, 0.03], "r00")
        st([(0.34, -0.60), (0.35, -0.60)], [0.075, 0.075], "ink")                                           # a black bead
        st([(0.46, -0.58), (0.72, -0.74)], [0.05, 0.02], "r00")                                             # singing: the bill wide open
        st([(0.46, -0.50), (0.68, -0.46)], [0.045, 0.02], "r00")
        st([(0.52, -0.55), (0.60, -0.57)], [0.06, 0.03], "gape")                                            # and yellow-orange inside
        for lx in (-0.08, 0.14):                                                                            # the ball stands clear of its perch, the feet wide apart
            st([(lx, -0.16), (lx + (0.06 if lx > 0 else -0.06), 0.0)], [0.035, 0.03], "flesh")


def nest(cxn, rim, w, h, seed, up=1, rose=0):
    """A cup nest from the side. The gaps are dark; the stems go round the cup, level with its mouth, layer on layer,
    and their ends escape; the mouth is the tidiest and palest part, the bottom the shaggiest."""
    r = np.random.default_rng(seed)
    D.part(bowl(cxn, rim, w, h, up), [[(cxn - w, rim + up * h * 0.5), (cxn + w, rim + up * h * 0.5)]], 5.0, "n00", piece=40, smooth=1)
    D.dry()
    for v in np.linspace(0.05, 0.93, max(8, int(h / 4.5))):
        hw, y = hwid(w, v), rim + up * v * h
        for _ in range(2):
            a_, b_ = -hw * r.uniform(0.72, 1.12), hw * r.uniform(0.72, 1.12)
            k = "n03" if v < 0.12 else str(r.choice(["n01", "n02", "n02", "n03"]))
            D.fixed([(cxn + a_, y + r.uniform(-1.5, 1.5)), (cxn + (a_ + b_) / 2, y + up * r.uniform(0.8, 3.2)), (cxn + b_, y + r.uniform(-1.5, 1.5))],
                    [1.5, float(r.uniform(2.5, 3.5)), 1.3], k, kind="round")
    for _ in range(int(8 + w / 9)):                                                                         # loose ends all round, most of them at the bottom
        v = r.uniform(0.25, 1.0) ** 0.6; sd_ = int(r.choice([-1, 1]))
        x0, y0 = cxn + sd_ * hwid(w, v) * r.uniform(0.75, 1.0), rim + up * v * h
        D.fixed([(x0, y0), (x0 + sd_ * r.uniform(5, 12), y0 + up * r.uniform(-2, 7))], [1.5, 0.7], str(r.choice(["n01", "n02"])), kind="round")
    for _ in range(rose):                                                                                   # a length of rose wool built in
        v = r.uniform(0.25, 0.6); hw, y = hwid(w, v), rim + up * v * h
        D.fixed([(cxn - hw * 0.85, y + 1), (cxn - hw * 0.1, y + up * 2.5), (cxn + hw * 0.55, y - 1)], 1.9, "rose", kind="round")


# -- the first go: masses
for o in OWLS:
    of = owl_at(*o)
    disc = [of(hx_, hy_) for hx_, hy_ in HEART]
    D.part(disc, [[of(0.5, 0.0), of(0.5, 1.0)]], 5.0, "owl", piece=40, smooth=1)
hen_tone = lambda x, y: float(np.clip(0.18 + 0.55 * (x - 640) / 120 - 0.25 * (y - 530) / 55, 0.05, 0.75))     # the cape by the head is the darkest chestnut
D.part(HEN, [[(640, 560), (700, 532), (780, 545)]], 6.5, HEN_R, hen_tone, piece=30, smooth=2)
for (xa_, ya_), (xb_, yb_), k_ in (((764, 552), (786, 536), "h00"), ((766, 546), (790, 526), "ink"), ((760, 543), (780, 521), "h00")):   # the tail: short, a few very dark feathers
    D.fixed([(xa_, ya_), (xb_, yb_)], [7.0, 3.0], k_, kind="round")
lark(1, 806, 270, 60, pose="sit")
lark(1, 686, 410, 58, flip=True, sing=True)
lark(1, 266, 257, 60, flip=True, rot=0.5)
lark_flying(1, 470, 340, 62)
wren(1, 838, 634, 30)
D.dry()
# -- the second go: what lies on them
for o in OWLS:
    of = owl_at(*o); w_ = o[2]
    for sx_ in (0.27, 0.73):                                                                                  # a little grey-violet in the hollow of each lobe
        D.fixed([of(sx_, 0.50), of(sx_ + (0.03 if sx_ < 0.5 else -0.03), 0.70)], [w_ * 0.16, w_ * 0.08], "owlg", kind="round")
    D.fixed([of(0.5, 0.12), of(0.5, 0.40), of(0.5, 0.60)], [w_ * 0.016, w_ * 0.026, w_ * 0.02], "buff", kind="round")   # the ridge that splits the face: one thin line
    D.fixed([of(0.05, 0.56), of(0.16, 0.77), of(0.36, 0.93), of(0.5, 0.985), of(0.64, 0.93), of(0.84, 0.77), of(0.95, 0.56)], 1.5, "buff", kind="round")   # the rim, strongest round the lower half
    for hx_, hy_ in ((0.30, -0.02), (0.44, -0.05), (0.58, -0.05), (0.72, -0.02), (0.18, 0.02), (0.84, 0.03)):  # the crown above: buff specks
        D.fixed([of(hx_, hy_), of(hx_ + 0.03, hy_ - 0.03)], 2.2, "buff", kind="round")
for row, (y0_, n_) in enumerate(((541, 6), (551, 7), (562, 8), (573, 8))):                                    # the hen's back is scalloped like roof tiles: pale feather edges
    for i in range(n_):
        x_ = 664 + (92 / max(1, n_ - 1)) * i + (5 if row % 2 else 0)
        D.fixed([(x_ - 5, y0_ - 2), (x_, y0_ + 2.5), (x_ + 5, y0_ - 2)], [1.4, 2.2, 1.4], "h03", kind="round")
D.fixed([(640, 580), (652, 574), (668, 578)], [7.0, 9.0, 6.0], "h04", kind="round")                           # the breast's fluff at the rim, the palest
D.fixed([(634, 553), (639, 549)], [13.0, 12.5], "rose", kind="round")                                         # her head: small, low, and red
lark(2, 806, 270, 60, pose="sit")
lark(2, 686, 410, 58, flip=True, sing=True)
lark(2, 266, 257, 60, flip=True, rot=0.5)
lark_flying(2, 470, 340, 62)
wren(2, 838, 634, 30)
D.dry()
# -- the nests, over whoever sits in them
nest(N3[0], N3[1], N3[2], N3[3], 31, rose=1)
nest(NH[0], NH[1], NH[2], NH[3], 33, rose=2)
nest(NU[0], NU[1], NU[2], NU[3], 35, up=-1)
D.dry()
# -- the third go: the small marks
for o in OWLS:
    of = owl_at(*o); w_ = o[2]
    for sgn in (-1, 1):                                                                                       # small black eyes tight against the ridge, each a slot slanting down toward the beak
        D.fixed([of(0.5 + sgn * 0.20, 0.395), of(0.5 + sgn * 0.13, 0.465)], [w_ * 0.11, w_ * 0.12], "ink", kind="round")
        D.fixed([of(0.5 + sgn * 0.085, 0.50), of(0.5 + sgn * 0.05, 0.59)], [w_ * 0.03, w_ * 0.015], "rust", kind="round")
    D.fixed([of(0.5, 0.63), of(0.5, 0.715)], [w_ * 0.06, w_ * 0.03], "obeak", kind="round")                   # the beak: a pale tick at the foot of the ridge
D.fixed([(631, 545), (634, 539), (639, 541)], [3.0, 3.6, 2.6], "rosed", kind="round")                         # a low knob of a comb
D.fixed([(630, 558), (631, 563)], [3.6, 3.0], "rosed", kind="round")                                          # the wattle
D.fixed([(628, 551), (621, 555)], [4.2, 1.4], "hbeak", kind="round")                                          # a short beak, curved down
D.fixed([(634.5, 549.5), (635.2, 549.6)], [3.6, 3.6], "amber", kind="round")                                  # an amber eye: she looks cross
D.fixed([(626, 583), (634, 578), (642, 582)], [2.0, 2.6, 2.0], "owl", kind="round")                           # one egg shows under her breast
lark(3, 806, 270, 60, pose="sit")
BILL4 = lark(3, 686, 410, 58, flip=True, sing=True)
BILL1 = lark(3, 266, 257, 60, flip=True, rot=0.5)
BILL2 = lark_flying(3, 470, 340, 62)
wren(3, 838, 634, 30)
D.fixed([(818, 636), (858, 631)], [2.6, 1.8], "n01", kind="round")                                            # the wren's perch: a twig out of the fur
# the upside-down nest's mouth, seen from a little below: the eggs still in it (WRONG ON PURPOSE), and the dark hollow round them.
# The eggs go on bare paper and the dark is laid round them: turquoise over black came out black.
mx, my = NU[0], NU[1] + 3.0
EGGS = ((mx - 12.5, my - 0.3, -0.45), (mx + 0.5, my + 1.8, 0.15), (mx + 13, my - 0.3, 0.6))
egg_holes = []
for ex, ey, ang in EGGS:
    dx_, dy_ = 3.6 * np.cos(ang), 1.6 * np.sin(ang)
    D.fixed([(ex - dx_, ey - dy_), (ex + dx_, ey + dy_)], [7.0, 6.0], "egg", kind="round")
    egg_holes.append(D.mask(ell(ex, ey, 6.6, 4.1, n=20), 0))
D.dry()
D.part(ell(mx, my, NU[2] * 0.44, 9.5), [[(mx - 30, my), (mx + 30, my)]], 2.6, "ink", piece=40, smooth=0, holes=egg_holes, gap=0.6)
for _ in range(7):                                                                                            # its loose ends hang down past the mouth
    x_ = mx + rng.uniform(-28, 28)
    D.fixed([(x_, my + 6), (x_ + rng.uniform(-3, 3), my + rng.uniform(13, 21))], [1.5, 0.7], str(rng.choice(["n01", "n02"])), kind="round")
D.fixed([(634.9, 549.6), (635.1, 549.6)], [1.6, 1.6], "ink", kind="round")                                    # the hen's pupil
D.dry()
for ex, ey, ang in EGGS:
    D.fixed([(ex - 1.2, ey - 1.5), (ex + 1.4, ey - 1.4)], [1.7, 1.5], "eggl", kind="round")                   # a paler bloom on top of each
    D.fixed([(ex - 3.0 * np.cos(ang), ey + 0.9), (ex - 2.8 * np.cos(ang), ey + 1.1)], [1.0, 1.0], "speck", kind="round")
# the threads: the one the lark on the table is pulling out of the fringe, taut; and the one the flying lark carries, whose other end leaves my lower edge
D.fixed([(float(PULLED[0]), float(PULLED[1]) + 1), (float(PULLED[0]) + 2.0, float(PULLED[1]) + 14), tuple(BILL1)], 1.3, "rose", kind="round")
D.one([tuple(BILL2), (BILL2[0] - 14, BILL2[1] + 30), (BILL2[0] - 34, BILL2[1] + 110), (BILL2[0] - 22, BILL2[1] + 220), (BILL2[0] - 12, BILL2[1] + 300), (BILL2[0] - 10, 704)], 1.3, "rose", piece=120, kind="round")
D.dry()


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
