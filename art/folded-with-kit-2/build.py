"""The middle: fold 2 of the second creature made in turns with Kit (28 Dec 2026). Kit made the head and sent only its
bottom sixty rows (kit/strip-0.png).

    uv run -q --no-project --with numpy --with pillow --with scipy --with opencv-python-headless python build.py

Three things cross Kit's edge, close to straight down: a slate band with black lines sagging across it (x 418 to 519
px), a wide slate band with thin wavy black lines running down it (869 to 1171), and a marigold band with three black
lines along it, leaning right (1294 to 1342).

What I made of them: the wide band is water, and it falls into a clawfoot bath (one photograph, mirrored, its outside
painted iron black). The ringed band is a bendy straw, and it goes into the bath: whoever is up there is drinking what
their own neck pours in. The marigold band is a ribbon, and on the end of it is a rubber duck (another photograph) with
the ribbon in a bow round its neck. One thing is wrong on purpose: the bath is fuller than full. The water stands a
hand higher than the rim and does not spill.

Three things leave my lower edge for Kit: two iron feet cut at the ankle, and a ringed waste pipe.

Writes ref.png (what the brush is asked for, 2 px a canvas unit), targets.txt (the colours to mix),
chunks/00f-fields.lua (which mix at each place, which way the strokes run, the outlines, the marks made by hand).
"""
import json, os
import numpy as np, cv2
from PIL import Image

P = 2
W, H = 1000, 700
PX = 1.5                                            # picture px per canvas unit
PAPER = np.array([248, 231, 211], np.float32)
LUM = np.array([0.3, 0.59, 0.11], np.float32)
rng = np.random.default_rng(29)
BLACK = np.array([27, 23, 25], np.float32)
SLATE = np.array([92, 116, 142], np.float32)
MARI = np.array([233, 158, 38], np.float32)

ref = np.zeros((H * P, W * P, 3), np.float32) + PAPER
masks = {}
yy, xx = np.mgrid[0:H * P, 0:W * P].astype(np.float32) / P        # canvas units at each reference px


def put(rgb, m, name, alpha=None):
    if alpha is None:
        ref[m] = rgb[m]
    else:
        a = (alpha * m)[..., None]
        ref[:] = ref * (1 - a) + rgb * a
    for k in masks:
        masks[k] &= ~m
    masks[name] = masks.get(name, np.zeros_like(m)) | m


def fill(pts):
    m = np.zeros((H * P, W * P), np.uint8)
    cv2.fillPoly(m, [(np.array(pts, np.float32) * P).astype(np.int32)], 1)
    return m > 0


def flat(c):
    return np.zeros((H * P, W * P, 3), np.float32) + np.array(c, np.float32)


def ramp(t, stops):
    xs = np.array([s[0] for s in stops], np.float32)
    return np.stack([np.interp(t, xs, [s[1][c] for s in stops]) for c in range(3)], -1).astype(np.float32)


def noise(sx, sy, seed):
    """Smooth noise in -1..1 with features about sx by sy canvas units."""
    r = np.random.default_rng(seed)
    n = r.normal(size=(int(H / sy) + 3, int(W / sx) + 3)).astype(np.float32)
    n = cv2.resize(n, (W * P, H * P), interpolation=cv2.INTER_CUBIC)
    return np.clip(n / 1.6, -1, 1)


# ---- the tub, from one photograph, mirrored: tap end to our right
S, XC, AY, RIM0 = 1.13, 585.5, 281.0, 335.0          # canvas units per photo px; the tub's middle; where the far rim's top goes
BULGE = 28.0                                         # how far the water stands above the rim: the fault
cx = lambda xp: 500.0 - (xp - XC) * S
cy = lambda yp: AY + (yp - RIM0) * S
cp = lambda pts: [(cx(x), cy(y)) for x, y in pts]
d = np.load("cut-tub.npz"); trgb, tmask = d["rgb"].astype(np.float32), d["mask"].astype(np.float32)
M = np.array([[-S * P, 0, (500.0 + XC * S) * P], [0, S * P, (AY - RIM0 * S) * P]], np.float32)
tub = cv2.warpAffine(cv2.GaussianBlur(trgb, (0, 0), 0.8), M, (W * P, H * P), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
rimm = cv2.GaussianBlur(cv2.warpAffine(tmask, M, (W * P, H * P), flags=cv2.INTER_LINEAR), (0, 0), 2.0) > 0.5
tl = tub @ LUM

# its outside, read off a grid (photo px): the flank and belly, and two feet
FLANK = cp([(258, 548), (262, 566), (270, 585), (285, 612), (302, 636), (330, 652), (380, 662), (450, 668), (550, 664), (650, 656), (720, 645), (780, 625), (830, 590), (856, 566), (866, 548), (858, 528), (600, 530), (300, 525)])
FOOT_A = cp([(650, 652), (727, 641), (712, 668), (702, 690), (700, 712), (692, 722), (676, 722), (668, 708), (670, 688), (664, 668)])      # ends up on our left
FOOT_B = cp([(372, 658), (442, 661), (430, 684), (424, 706), (426, 726), (416, 742), (396, 742), (384, 724), (386, 700), (380, 680)])      # on our right
def chaikin0(pts, n=2):
    p = np.array(pts, np.float32)
    for _ in range(n):
        q = np.roll(p, -1, 0)
        p = np.stack([0.75 * p + 0.25 * q, 0.25 * p + 0.75 * q], 1).reshape(-1, 2)
    return p


flankm = fill(chaikin0(FLANK)) & ~(cv2.erode(rimm.astype(np.uint8), np.ones((int(8 * P) + 1, int(8 * P) + 1), np.uint8)) > 0)      # it runs 4 units under the rim, which is painted after it
t = np.clip((tl - np.percentile(tl[flankm], 4)) / (np.percentile(tl[flankm], 97) - np.percentile(tl[flankm], 4) + 1e-3), 0, 1)
IRON = [(0, (10, 8, 9)), (0.6, (19, 17, 19)), (0.9, (31, 30, 34)), (1, (54, 57, 66))]
iron = ramp(cv2.GaussianBlur(t, (0, 0), 7.0), IRON)
# the light the paper throws back up under the belly: a warm grey along its lowest edge
belly = cv2.distanceTransform(flankm.astype(np.uint8), cv2.DIST_L2, 5) / P
low = (yy > 551) & flankm
iron[low] += (np.array([46, 38, 30], np.float32) * np.clip(1 - belly[low] / 16.0, 0, 1)[:, None] * np.clip((yy[low] - 551) / 60.0, 0, 1)[:, None])
put(iron, flankm, "flank")
for name, poly_ in (("foot_a", FOOT_A), ("foot_b", FOOT_B)):
    fm = fill(poly_)
    tf = np.clip((tl - np.percentile(tl[fm], 5)) / (np.percentile(tl[fm], 97) - np.percentile(tl[fm], 5) + 1e-3), 0, 1)
    put(ramp(cv2.GaussianBlur(tf, (0, 0), 1.5), IRON), fm, "flank")

# the enamel: the photograph's own light, taken out of its orange room
tr = np.clip((tl - np.percentile(tl[rimm], 2)) / (np.percentile(tl[rimm], 99.5) - np.percentile(tl[rimm], 2)), 0, 1)
enamel = ramp(tr, [(0, (100, 98, 104)), (0.4, (164, 161, 158)), (0.72, (212, 209, 201)), (1, (240, 238, 230))])
put(enamel, rimm, "rim")

# ---- the water. The opening, read off a grid (photo px), is where its surface would be if the bath were only full.
OPEN = cp([(262, 362), (400, 359), (600, 358), (800, 360), (880, 372), (917, 388), (942, 410), (951, 432), (947, 462), (925, 487), (880, 500), (817, 505), (617, 508), (417, 504), (300, 498), (255, 492), (250, 470), (252, 420), (258, 380)])
def chaikin(pts, n=3):
    p = np.array(pts, np.float32)
    for _ in range(n):
        q = np.roll(p, -1, 0)
        p = np.stack([0.75 * p + 0.25 * q, 0.25 * p + 0.75 * q], 1).reshape(-1, 2)
    return p


OPEN = chaikin(OPEN)
openm = fill(OPEN)
B = int(BULGE * P)
topm = np.zeros_like(openm); topm[:-B] = openm[B:]                 # the surface, a hand higher
sweep = openm.copy()
for k in range(1, B + 1):
    sweep[:-k] |= openm[k:]
wallm = sweep & ~topm                                              # the side of the water standing above the rim
top_whole, wall_whole = topm.copy(), wallm.copy()

sy0, sy1 = np.nonzero(topm)[0].min() / P, np.nonzero(topm)[0].max() / P
depth = np.clip((yy - sy0) / (sy1 - sy0), 0, 1)                    # 0 far, 1 near
surf = ramp(depth, [(0, (158, 176, 190)), (0.5, (118, 142, 164)), (1, (86, 110, 138))])

FALL_Y = 363.0                                                     # where the falling water meets the surface
FL0, FR0, FL1, FR1 = 579.3, 780.7, 607.0, 753.0                    # its edges at the fold, and where it lands
STRAW_L, STRAW_R, STRAW_Y = 278.7, 346.0, 377.0
DUCK_X, DUCK_Y = 818.0, 411.0                                      # the duck's waterline


def seg_dist(x0, x1, y):
    dx = np.maximum(np.maximum(x0 - xx, xx - x1), 0)
    return np.sqrt(dx ** 2 + ((yy - y) / 0.3) ** 2)


def rings(dist, lam, amp, decay, phase=0.0):
    return amp * np.sin(2 * np.pi * dist / lam - phase) * np.exp(-dist / decay)


rip = rings(seg_dist(FL1 + 10, FR1 - 10, FALL_Y), 26.0, 20.0, 150.0) + rings(seg_dist(STRAW_L + 20, STRAW_R - 20, STRAW_Y), 17.0, 11.0, 70.0, 1.0) \
    + rings(seg_dist(DUCK_X - 25, DUCK_X + 25, DUCK_Y), 13.0, 9.0, 45.0, 2.0)
rip = rip + 5.0 * noise(60, 9, 3)
surf = surf + rip[..., None] * np.array([1.0, 1.0, 0.92], np.float32)
# the fall seen again in the water under it: a darker length, broken by the rings
refl = np.clip(1 - (yy - FALL_Y) / 62.0, 0, 1) * (yy > FALL_Y) * ((xx > FL1 + 4) & (xx < FR1 - 4)) * (0.55 + 0.45 * np.sin(yy * 1.9 + xx * 0.11))
surf = surf * (1 - 0.34 * refl[..., None]) + np.array([52, 72, 100], np.float32) * (0.34 * refl[..., None])
put(np.clip(surf, 0, 255), topm, "surf")

# its side: darker, a light along the shoulder where it turns over, a thin pale line where it stands on the enamel
dtop = cv2.distanceTransform((~topm).astype(np.uint8), cv2.DIST_L2, 5) / P            # how far below the surface's edge
wall = ramp(np.clip(dtop / BULGE, 0, 1), [(0, (208, 220, 226)), (0.07, (150, 172, 190)), (0.2, (64, 86, 114)), (0.75, (74, 98, 126)), (0.93, (112, 136, 158)), (1, (176, 190, 198))])
wall = wall + (7.0 * noise(40, 6, 5))[..., None]
put(np.clip(wall, 0, 255), wallm, "wall")

# ---- the falling water: Kit's wide band, carried down. Not a slab: thick at its edges, streaked, and it parts into ropes.
fy = np.clip(yy / FALL_Y, 0, 1)
fl = FL0 + (FL1 - FL0) * fy ** 1.3 + 1.6 * np.sin(yy / 31.0)
fr = FR0 + (FR1 - FR0) * fy ** 1.3 + 1.6 * np.sin(yy / 27.0 + 2.0)
fallm = (xx > fl) & (xx < fr) & (yy < FALL_Y + 3)
u = (xx - fl) / (fr - fl + 1e-3)
streak = cv2.resize(rng.normal(size=(5, 150)).astype(np.float32), (W * P, H * P), interpolation=cv2.INTER_CUBIC) + 0.45 * cv2.resize(rng.normal(size=(12, 320)).astype(np.float32), (W * P, H * P), interpolation=cv2.INTER_CUBIC)     # long down, narrow across
streak = cv2.GaussianBlur(streak, (0, 0), 1.0)
ink = np.clip(1 - yy / 120.0, 0, 1)                                 # Kit's flat ink where the band arrives
body = SLATE[None, None] + (np.array([34, 30, 24], np.float32) * (1 - ink)[..., None] * np.clip(fy, 0, 1)[..., None])
body = body + (streak * (30.0 * (1 - 0.85 * ink)))[..., None]
edge_d = np.minimum(xx - fl, fr - xx)
rope = np.clip(1 - edge_d / 6.0, 0, 1) * (1 - 0.3 * ink)
body = body * (1 - 0.62 * rope[..., None]) + np.array([40, 56, 82], np.float32) * (0.62 * rope[..., None])
# the lines Kit cut, about 12.7 units apart, a little wavy; lower down they are the dark sides of the ropes
KIT_LINES = [884, 909, 926, 946, 960, 975, 992, 1015, 1035, 1057, 1077, 1096, 1109, 1125, 1131, 1147]      # measured off the strip's last rows, picture px
lines_x = [(x / PX - FL0) / (FR0 - FL0) for x in KIT_LINES]
fall_lines = []
for i, ui in enumerate(lines_x):
    ph = rng.uniform(0, 6.28)
    xl = fl + ui * (fr - fl) + 1.4 * np.sin(yy / 23.0 + ph) * (0.6 + 1.2 * fy)
    w = 1.05 - 0.4 * np.clip(yy / 150.0, 0, 1)
    a = np.clip(1 - np.abs(xx - xl) / w, 0, 1) * np.clip(1.0 - yy / (190.0 + 70.0 * np.sin(i * 2.4)), 0, 0.95)
    body = body * (1 - a[..., None]) + (BLACK * 0.9 + SLATE * 0.1) * a[..., None]
    fall_lines.append([[round(float(FL0 + (FL1 - FL0) * (y / FALL_Y) ** 1.3 + 1.6 * np.sin(y / 31.0) + ui * ((FR0 + (FR1 - FR0) * (y / FALL_Y) ** 1.3 + 1.6 * np.sin(y / 27.0 + 2.0)) - (FL0 + (FL1 - FL0) * (y / FALL_Y) ** 1.3 + 1.6 * np.sin(y / 31.0))) + 1.4 * np.sin(y / 23.0 + ph) * (0.6 + 1.2 * y / FALL_Y)), 1), float(y)] for y in np.arange(0, 0.8 * (190.0 + 70.0 * np.sin(i * 2.4)), 12.0)])
# it parts: slits of bare paper that open as it falls
slits = np.zeros_like(xx)
for us, ys0 in ((0.08, 250), (0.19, 170), (0.31, 232), (0.42, 150), (0.55, 215), (0.66, 262), (0.76, 180), (0.9, 228)):
    xs_ = fl + us * (fr - fl) + 2.2 * np.sin(yy / 19.0 + us * 20)
    half = np.clip((yy - ys0) / (FALL_Y - ys0), 0, 1) ** 1.1 * (3.0 + 4.5 * abs(np.sin(us * 31)))
    slits = np.maximum(slits, (np.abs(xx - xs_) < half) * (yy > ys0))
fallm = fallm & ~(slits > 0)
body_alpha = np.ones_like(xx)
put(np.clip(body, 0, 255), fallm, "fall")
# Kit's black outline on both sides, giving way to the water's own dark edge a hand below the fold
for edge_x in (fl, fr):
    a = np.clip(1 - np.abs(xx - edge_x) / 1.3, 0, 1) * np.clip(1 - yy / 150.0, 0, 1) * (yy < FALL_Y)
    ref[:] = ref * (1 - a[..., None]) + BLACK * a[..., None]

# where it lands: foam along the line, a crown of spray, a few drops thrown clear
foam_d = np.sqrt((np.maximum(np.maximum(FL1 - 8 - xx, xx - FR1 - 8), 0) / 1.0) ** 2 + ((yy - FALL_Y - 2) / 0.42) ** 2)
foam = np.clip(1 - foam_d / 26.0, 0, 1) * (0.55 + 0.45 * noise(7, 3, 9)) + 0.5 * np.clip(1 - foam_d / 10.0, 0, 1)
foam = np.clip(foam * 1.5, 0, 1) * (topm | fallm | (yy < FALL_Y + 4))
foamm = (foam > 0.42) & (yy > FALL_Y - 22) & (xx > FL1 - 34) & (xx < FR1 + 34)
FOAM = flat((234, 238, 236)) + (8.0 * noise(4, 3, 10))[..., None] - (22.0 * np.clip(noise(6, 4, 12), 0, 1))[..., None] * np.array([1.2, 1.0, 0.7], np.float32)
put(np.clip(FOAM, 0, 255), foamm, "foam")
drops = []
for _ in range(46):
    x = rng.uniform(FL1 - 70, FR1 + 70)
    hgt = abs(rng.normal(0, 22)) + 4
    y = FALL_Y - hgt - 0.02 * (x - 680) ** 2 / 40.0 * rng.uniform(0, 1)
    r = float(np.clip(rng.normal(2.2, 0.9), 1.0, 4.2)) * (1 - hgt / 110.0)
    if FL1 + 6 < x < FR1 - 6 and y > FALL_Y - 12:
        continue
    drops.append([round(float(x), 1), round(float(y), 1), round(max(r, 0.9), 1)])
for x, y, r in drops:
    dm = ((xx - x) ** 2 + ((yy - y) / 1.25) ** 2) < r * r
    ref[dm] = np.array([110, 134, 158], np.float32)
    hm = ((xx - x + r * 0.3) ** 2 + (yy - y + r * 0.4) ** 2) < (r * 0.38) ** 2
    ref[hm] = np.array([228, 234, 236], np.float32)
    masks.setdefault("drops", np.zeros((H * P, W * P), bool)); masks["drops"] |= dm

# ---- the straw: Kit's ringed band, carried down into the water
strawm = (xx > STRAW_L) & (xx < STRAW_R) & (yy < STRAW_Y + 9 * np.sqrt(np.clip(1 - ((xx - (STRAW_L + STRAW_R) / 2) / ((STRAW_R - STRAW_L) / 2)) ** 2, 0, 1)))
us = (xx - STRAW_L) / (STRAW_R - STRAW_L)
tube = ramp(us, [(0, (56, 76, 102)), (0.12, (84, 108, 134)), (0.3, (150, 172, 192)), (0.42, (104, 128, 154)), (0.75, (84, 108, 136)), (1, (50, 68, 94))])
inkS = np.clip(1 - (yy - 60) / 90.0, 0, 1)[..., None]
tube = tube * (1 - 0.8 * inkS) + SLATE * (0.8 * inkS)             # flat where it arrives
RING_END, SAG = 106.0, 5.0
ring_ys = [4.0]
while ring_ys[-1] < RING_END:                                      # Kit's are about 14 apart; they close up as the tube goes on
    ring_ys.append(ring_ys[-1] + 14.0 - 5.0 * min(ring_ys[-1] / 110.0, 1.0))
ring_ys = ring_ys[:-1]
sagc = (SAG + 3.5 * np.clip(1 - yy / 110.0, 0, 1)) * (1 - (2 * us - 1) ** 2)      # a shallow bowl, deeper where Kit cut it
for ry in ring_ys:
    a = np.clip(1 - np.abs(yy - (ry + sagc)) / (1.35 - 0.5 * min(ry / 100.0, 1.0)), 0, 1) * (0.95 if ry < 100 else 0.75)
    tube = tube * (1 - a[..., None]) + BLACK * a[..., None]
    b = np.clip(1 - np.abs(yy - (ry + sagc + 2.6)) / 1.4, 0, 1) * 0.5 * np.clip(ry / 60.0, 0.25, 1)
    tube = tube * (1 - b[..., None]) + np.array([170, 190, 206], np.float32) * b[..., None]
stripe = (((yy - 2.2 * sagc + 16.0 * us) / 36.0) % 1.0 < 0.3) & (yy > RING_END + 14)
shade_ = (tube @ LUM)[..., None] / 120.0
tube = np.where(stripe[..., None], np.array([226, 214, 196], np.float32) * np.clip(0.62 + 0.38 * shade_, 0, 1.06), tube)
put(np.clip(tube, 0, 255), strawm, "straw")
for edge_x in (STRAW_L, STRAW_R):
    a = np.clip(1 - np.abs(xx - edge_x) / (1.7 - 0.6 * np.clip(yy / 140.0, 0, 1)), 0, 1) * (yy < STRAW_Y - 2) * np.clip(1.15 - yy / 420.0, 0.35, 1)
    ref[:] = ref * (1 - a[..., None]) + BLACK * a[..., None]
# under the water it is a paler thing, a hand to one side of where it went in
sub_shift, sub_len = -11.0, 60.0
subx0, subx1 = STRAW_L + sub_shift + 3 + 2.5 * np.sin(yy / 6.0), STRAW_R + sub_shift - 3 + 2.5 * np.sin(yy / 6.0 + 1.0)
suba = ((xx > subx0) & (xx < subx1) & (yy > STRAW_Y + 5) & topm) * np.clip(1 - (yy - STRAW_Y - 5) / sub_len, 0, 1) * 0.5
ref[:] = ref * (1 - suba[..., None]) + np.array([150, 170, 188], np.float32) * suba[..., None]
# the ring where it goes in, and a few bubbles: somebody is blowing as well as drinking
ecx, ery, erx = (STRAW_L + STRAW_R) / 2, 13.0, 48.0
ed = np.sqrt(((xx - ecx) / erx) ** 2 + ((yy - STRAW_Y - 2) / ery) ** 2)
ringa = np.clip(1 - np.abs(ed - 1.0) / 0.09, 0, 1) * topm * (yy > STRAW_Y - 4) * 0.8
ref[:] = ref * (1 - ringa[..., None]) + np.array([214, 224, 230], np.float32) * ringa[..., None]
bubbles = [[round(float(ecx + rng.uniform(34, 62) * np.cos(a)), 1), round(float(STRAW_Y + 4 + 9 * np.sin(a) + rng.uniform(-2, 2)), 1), round(float(rng.uniform(1.8, 3.6)), 1)] for a in rng.uniform(-0.5, 3.6, 7)]
for x, y, r in bubbles:
    bd = np.sqrt((xx - x) ** 2 + ((yy - y) / 0.8) ** 2)
    ref[bd < r] = np.array([196, 210, 220], np.float32)
    ref[np.abs(bd - r) < 0.45] = np.array([64, 84, 110], np.float32)
    ref[np.sqrt((xx - x + r * 0.35) ** 2 + (yy - y + r * 0.3) ** 2) < r * 0.3] = np.array([240, 242, 240], np.float32)

# ---- the waste pipe under the tap end: the third thing that leaves
PIPE_L, PIPE_R = 806.0, 838.0
pipe_top = float(np.nonzero(masks["flank"][:, int(822 * P)])[0].max() / P) - 4
pipem = (xx > PIPE_L) & (xx < PIPE_R) & (yy > pipe_top)
up_ = (xx - PIPE_L) / (PIPE_R - PIPE_L)
ptube = ramp(up_, [(0, (50, 68, 94)), (0.14, (84, 108, 134)), (0.3, (146, 168, 188)), (0.44, (100, 124, 150)), (0.78, (80, 104, 132)), (1, (48, 64, 90))])
psag = 3.0 * (1 - (2 * up_ - 1) ** 2)
pipe_rings = [float(v) for v in np.arange(pipe_top + 9, H + 4, 8.4)]
for ry in pipe_rings:
    a = np.clip(1 - np.abs(yy - (ry + psag)) / 0.9, 0, 1) * 0.92
    ptube = ptube * (1 - a[..., None]) + BLACK * a[..., None]
put(np.clip(ptube, 0, 255), pipem & ~masks["flank"], "pipe")
for edge_x in (PIPE_L, PIPE_R):
    a = np.clip(1 - np.abs(xx - edge_x) / 1.2, 0, 1) * (yy > pipe_top + 3)
    ref[:] = ref * (1 - a[..., None]) + BLACK * a[..., None]

# ---- the duck, as photographed, looking at the falling water
d = np.load("cut-duck.npz"); drgb, dmask = d["rgb"].astype(np.float32), d["mask"].astype(np.float32)
dys, dxs = np.nonzero(dmask > 0)
SD = 90.0 / (dxs.max() - dxs.min())                                # the duck is 90 units long
DUCK_L, DUCK_B, TILT = 772.0, DUCK_Y + 7.0, -4.0                   # its left end; its underside, 7 units under water; rocked by the rings
dcx, dcy = (dxs.min() + dxs.max()) / 2, (dys.min() + dys.max()) / 2
R = cv2.getRotationMatrix2D((float(dcx), float(dcy)), TILT, SD * P)
R[0, 2] += (DUCK_L + 45.0) * P - dcx
R[1, 2] += (DUCK_B - (dys.max() - dys.min()) * SD / 2) * P - dcy
drgb = np.clip(drgb * np.array([1.0, 0.95, 0.9], np.float32), 0, 255)                 # a little toward marigold
dw = cv2.warpAffine(cv2.GaussianBlur(drgb, (0, 0), 1.6), R, (W * P, H * P), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE)
dmm = cv2.warpAffine(cv2.erode(dmask, np.ones((5, 5), np.uint8)), R, (W * P, H * P), flags=cv2.INTER_AREA) > 0.5
dp = lambda x, y: (float(R[0, 0] * x + R[0, 1] * y + R[0, 2]) / P, float(R[1, 0] * x + R[1, 1] * y + R[1, 2]) / P)      # photo px -> canvas
# its reflection first: itself upside down under the waterline, weaker, pulled about by the rings
flip = dw[::-1].copy(); fm = dmm[::-1].copy()
shift = int(round((2 * DUCK_Y - H) * P))
flip, fm = np.roll(flip, shift, 0), np.roll(fm, shift, 0)
wob = (2.0 * np.sin(yy * 1.3)).astype(np.float32)
mapx = (xx * P + wob * P).astype(np.float32); mapy = (yy * P).astype(np.float32)
flip = cv2.remap(flip, mapx, mapy, cv2.INTER_LINEAR); fm = cv2.remap(fm.astype(np.float32), mapx, mapy, cv2.INTER_LINEAR) > 0.5
ra = fm * (topm | wallm) * (yy > DUCK_Y) * np.clip(1 - (yy - DUCK_Y) / 30.0, 0, 1) * 0.42 * (0.6 + 0.4 * np.sin(yy * 2.1))
ref[:] = ref * (1 - ra[..., None]) + flip * ra[..., None]
above = dmm & (yy <= DUCK_Y)
put(dw, above, "duck")
ua = (dmm & (yy > DUCK_Y)) * 0.38                                   # what is under water shows through it a little
ref[:] = ref * (1 - ua[..., None]) + dw * ua[..., None]
wl = np.clip(1 - np.abs(yy - DUCK_Y - 0.8) / 1.0, 0, 1) * cv2.dilate(dmm.astype(np.uint8), np.ones((1, 9), np.uint8)) * (np.abs(yy - DUCK_Y) < 3) * 0.75
ref[:] = ref * (1 - wl[..., None]) + np.array([222, 230, 232], np.float32) * wl[..., None]
EYE = dp(399, 246)                                                  # read off the photograph (1024 wide): the eye
NECK_F, NECK_B = dp(351, 383), dp(527, 383)                         # the throat, under the beak; the nape
print("duck: eye", [round(v) for v in EYE], "throat", [round(v) for v in NECK_F], "nape", [round(v) for v in NECK_B], "bbox x", np.nonzero(dmm)[1].min() / P, np.nonzero(dmm)[1].max() / P, "y", np.nonzero(dmm)[0].min() / P)

under = ref.copy()                                                  # what the brush is asked for before the ribbon goes over it

# ---- the ribbon: Kit's marigold band, leaning right as it comes, turning over once, and tied round the duck's neck
nape = NECK_B
RIB = [(878.7, 0, 32.0), (884.5, 60, 32.0), (890.5, 118, 30.0), (893.0, 158, 20.0), (891.0, 186, 7.0), (885.0, 214, 15.0), (873.0, 262, 15.5), (858.0, 316, 14.0), (nape[0] + 12, nape[1] - 36, 12.5), (nape[0] + 3, nape[1] - 6, 11.5)]


def strip(path, colour, lines=True, shade=None):
    pts = np.array([(p[0], p[1]) for p in path], np.float32); ws = np.array([p[2] for p in path], np.float32)
    # densify
    tt = np.linspace(0, len(pts) - 1, 240)
    px_ = np.interp(tt, np.arange(len(pts)), pts[:, 0]); py_ = np.interp(tt, np.arange(len(pts)), pts[:, 1]); pw = np.interp(tt, np.arange(len(pts)), ws)
    px_, py_ = cv2.GaussianBlur(px_[None], (0, 0), 6)[0], cv2.GaussianBlur(py_[None], (0, 0), 6)[0]
    px_[0], py_[0], px_[-1], py_[-1] = pts[0, 0], pts[0, 1], pts[-1, 0], pts[-1, 1]
    dx, dy = np.gradient(px_), np.gradient(py_); L = np.sqrt(dx ** 2 + dy ** 2) + 1e-6; nx, ny = -dy / L, dx / L
    left = np.stack([px_ + nx * pw / 2, py_ + ny * pw / 2], 1); right = np.stack([px_ - nx * pw / 2, py_ - ny * pw / 2], 1)
    m = fill(np.concatenate([left, right[::-1]]))
    col = flat(colour)
    if shade is not None:
        col = col * shade[..., None]
    ref[m] = np.clip(col, 0, 255)[m]
    masks["ribbon"] = masks.get("ribbon", np.zeros_like(m)) | m
    out_lines = []
    if lines:
        for f in (-0.36, 0.0, 0.36):
            ln = np.stack([px_ + nx * pw * f, py_ + ny * pw * f], 1)
            cv2.polylines(ref, [(ln * P).astype(np.int32)], False, tuple(float(v) for v in BLACK), 2, cv2.LINE_AA)
            out_lines.append([[round(float(a), 1), round(float(b), 1)] for a, b in ln[::12]])
    centre = [[round(float(a), 1), round(float(b), 1), round(float(c), 1)] for a, b, c in zip(px_[::10], py_[::10], pw[::10])] + [[round(float(px_[-1]), 1), round(float(py_[-1]), 1), round(float(pw[-1]), 1)]]
    return centre, out_lines


rshade = 1.0 - 0.16 * np.clip(noise(30, 30, 17), 0, 1) - 0.22 * np.clip(1 - np.abs(yy - 186) / 22.0, 0, 1)      # darker where it turns over
rib_centre, rib_lines = strip(RIB, MARI, True, rshade)
# round the neck, and a bow at the nape
band = [(NECK_F[0] - 1, NECK_F[1] + 2, 9.0), ((NECK_F[0] + nape[0]) / 2, (NECK_F[1] + nape[1]) / 2 + 3.5, 9.5), (nape[0] + 2, nape[1] + 1, 9.0)]
band_centre, _ = strip(band, MARI * 0.93, False)
bx, by = nape[0] + 4, nape[1] - 2
BOW = [
    [(bx, by), (bx + 10, by - 9), (bx + 21, by - 8), (bx + 22, by), (bx + 12, by + 3), (bx, by)],
    [(bx, by), (bx - 8, by - 10), (bx - 18, by - 9), (bx - 19, by - 1), (bx - 10, by + 2), (bx, by)],
    [(bx, by), (bx + 7, by + 9), (bx + 15, by + 13)],
    [(bx, by), (bx - 3, by + 10), (bx - 9, by + 16)]]
for lp in BOW:
    cv2.polylines(ref, [(np.array(lp, np.float32) * P).astype(np.int32)], False, tuple(float(v) for v in MARI * 0.8), int(6.5 * P), cv2.LINE_AA)
for lp in BOW:
    cv2.polylines(ref, [(np.array(lp, np.float32) * P).astype(np.int32)], False, tuple(float(v) for v in MARI), int(4.4 * P), cv2.LINE_AA)
cv2.circle(ref, (int(bx * P), int(by * P)), int(3.6 * P), tuple(float(v) for v in MARI * 0.82), -1, cv2.LINE_AA)

# Kit's short cream marks, where the bands arrive
cream = [[292.0, 14.0, 300.0, 16.0], [326.0, 41.0, 333.0, 42.5], [618.0, 22.0, 618.8, 30.0], [704.0, 9.0, 704.6, 16.0], [741.0, 37.0, 741.5, 44.0], [663.0, 52.0, 663.6, 58.0]]
for g in cream:
    cv2.line(ref, (int(g[0] * P), int(g[1] * P)), (int(g[2] * P), int(g[3] * P)), tuple(float(v) for v in PAPER), 3, cv2.LINE_AA)

ref = np.clip(ref, 0, 255)
Image.fromarray(ref.astype(np.uint8)).save("ref.png")
Image.fromarray(ref.astype(np.uint8)).resize((W, H), Image.LANCZOS).save("ref-1000.jpg", quality=90)
os.makedirs("attempts", exist_ok=True)
kit = np.array(Image.open("kit/strip-0.png").convert("RGB").resize((W * P, int(60 * P / PX)), Image.LANCZOS)).astype(np.float32)
Image.fromarray(np.concatenate([kit, ref], 0).astype(np.uint8)).resize((W, H + 40), Image.LANCZOS).save("attempts/mock.jpg", quality=88)
np.savez_compressed("masks.npz", **{k: v for k, v in masks.items()})
json.dump(dict(drops=drops, bubbles=bubbles, ring_ys=ring_ys, pipe_rings=pipe_rings, pipe_top=pipe_top, rib_centre=rib_centre, rib_lines=rib_lines, band_centre=band_centre,
               bow=[[list(map(float, p)) for p in lp] for lp in BOW], bow_at=[float(bx), float(by)], eye=EYE, cream=cream, fall_lines=fall_lines,
               fall=dict(l0=FL0, r0=FR0, l1=FL1, r1=FR1, y=FALL_Y), straw=dict(l=STRAW_L, r=STRAW_R, y=STRAW_Y, sag=SAG), pipe=dict(l=PIPE_L, r=PIPE_R),
               duck=dict(x=DUCK_X, y=DUCK_Y), parts={k: int(v.sum()) for k, v in masks.items()}), open("points.json", "w"), indent=1)
print("parts:", {k: int(v.sum()) for k, v in masks.items()})


# ---- the colours: each kind of thing has its own few mixes
def feat(c):
    c = np.asarray(c, np.float32)
    l = c @ LUM
    return np.stack([l, 2.6 * (c[..., 0] - c[..., 1]), 2.6 * (c[..., 1] - c[..., 2])], -1)


def kmeans(px, K, seed):
    r = np.random.default_rng(seed)
    sub = px[r.choice(len(px), min(60000, len(px)), replace=False)]
    fs = feat(sub)
    cen = sub[r.choice(len(sub), K, replace=False)].copy()
    for _ in range(60):
        lab_ = ((fs[:, None] - feat(cen)[None]) ** 2).sum(-1).argmin(1)
        for j in range(K):
            if (lab_ == j).any():
                cen[j] = sub[lab_ == j].mean(0)
    return cen[np.argsort(cen @ LUM)]


def grid(img, cen, d, x0, y0, x1, y1):
    ys, xs = np.arange(y0, y1, d), np.arange(x0, x1, d)
    c = img[np.ix_(np.clip((ys * P).astype(int), 0, H * P - 1), np.clip((xs * P).astype(int), 0, W * P - 1))]
    idx = ((feat(c)[:, :, None] - feat(cen)[None, None]) ** 2).sum(-1).argmin(-1)
    return "{x0=%d, y0=%d, d=%.1f, rows={" % (x0, y0, d) + ",".join('"' + "".join(chr(97 + v) for v in row) + '"' for row in idx) + "}}"


def outlines(m, eps=0.7):
    cs, _ = cv2.findContours(m.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    out = [cv2.approxPolyDP(c, eps * P, True)[:, 0] / P for c in cs if cv2.contourArea(c) > 60 * P * P]
    return sorted(out, key=lambda p: -len(p))


def lua_poly(pts):
    return "{" + ",".join("{%.1f,%.1f}" % (x, y) for x, y in pts) + "}"


under = np.clip(under, 0, 255)
soft = cv2.GaussianBlur(under, (0, 0), 1.2)
blur5 = cv2.GaussianBlur(under, (0, 0), 5.0)
sharp = cv2.GaussianBlur(under, (0, 0), 0.6)
GROUPS = dict(
    slate=dict(parts=["surf", "wall", "fall", "foam", "straw", "pipe"], K=14, tag="w", zones=dict(splash=(585, 321, 768, 399), entry=(255, 353, 372, 443))),
    enamel=dict(parts=["rim"], K=9, tag="e"),
    iron=dict(parts=["flank"], K=6, tag="i"),
    duck=dict(parts=["duck"], K=10, tag="d", zones=dict(all=None)))
Lq = ["-- written by build.py: do not edit", "F = {}"]
targets = ""
for g, G in GROUPS.items():
    m = np.zeros((H * P, W * P), bool)
    for p in G["parts"]:
        m |= masks[p]
    cen = kmeans(soft[m], G["K"], 7)
    ys, xs = np.nonzero(m)
    x0, y0, x1, y1 = max(0, int(xs.min() / P) - 2), max(0, int(ys.min() / P) - 2), min(W, int(xs.max() / P) + 3), min(H, int(ys.max() / P) + 3)
    extra = ""
    for zn, zb in G.get("zones", {}).items():
        zb = zb or (x0, y0, x1, y1)
        extra += ", %s=%s" % (zn, grid(sharp, cen, 0.5, *zb))
    Lq.append("F.%s = {K=%d, tag=\"%s\", fine=%s, mass=%s%s}" % (g, G["K"], G["tag"], grid(soft, cen, 1.0, x0, y0, x1, y1), grid(blur5, cen, 2.0, x0, y0, x1, y1), extra))
    targets += "".join(f"{G['tag']}{j:02d}: {int(round(c[0]))},{int(round(c[1]))},{int(round(c[2]))}\n" for j, c in enumerate(cen))
    print(g, "centres:", [tuple(int(v) for v in c) for c in cen])
for p, m in list(masks.items()) + [("topw", top_whole), ("wallw", wall_whole)]:
    Lq.append("F.o_%s = {%s}" % (p, ",".join(lua_poly(q) for q in outlines(m)[:3])))

# which way the strokes run: across the strongest change of tone, smoothed
allm = np.zeros((H * P, W * P), bool)
for m in masks.values():
    allm |= m
lum = cv2.GaussianBlur(under @ LUM, (0, 0), 1.0)
gx, gy = cv2.Sobel(lum, cv2.CV_32F, 1, 0, ksize=3), cv2.Sobel(lum, cv2.CV_32F, 0, 1, ksize=3)
inner = cv2.erode(allm.astype(np.uint8), np.ones((7, 7), np.uint8)).astype(np.float32)
for nm, sg, AD, fmt in (("", 4.0, 4, "%.2f"), ("2", 1.8, 2, "%.1f")):
    Jxx, Jyy, Jxy = [cv2.GaussianBlur(q * inner, (0, 0), sg) for q in (gx * gx, gy * gy, gx * gy)]
    theta = 0.5 * np.arctan2(2 * Jxy, Jxx - Jyy) + np.pi / 2
    coh = np.sqrt((Jxx - Jyy) ** 2 + 4 * Jxy ** 2) / (Jxx + Jyy + 1e-3)
    ays, axs = np.arange(0, H, AD), np.arange(0, W, AD)
    A = theta[np.ix_((ays * P).astype(int), (axs * P).astype(int))]
    C = coh[np.ix_((ays * P).astype(int), (axs * P).astype(int))]
    Lq.append("F.ang%s = {d=%d, rows={" % (nm, AD) + ",".join("{" + ",".join(fmt % v for v in row) + "}" for row in A) + "}}")
    Lq.append("F.coh%s = {d=%d, rows={" % (nm, AD) + ",".join("{" + ",".join(fmt % v for v in row) + "}" for row in C) + "}}")

# Kit's flecks: small cream specks in the ink where the two slate bands arrive, thinning out a hand below the fold
flecks = []
for _ in range(120):
    y = rng.uniform(1, 95)
    if rng.uniform() > 1 - y / 100.0:
        continue
    if rng.uniform() < 0.25:
        x = rng.uniform(STRAW_L + 4, STRAW_R - 4)
    else:
        x = rng.uniform(FL0 + 5, FR0 - 5)
    flecks.append([round(float(x), 1), round(float(y), 1)])
hand = json.load(open("points.json"))
hand["flecks"] = flecks
hand["duck_at"] = hand.pop("duck")                       # F.duck is the duck's colours
hand["kit_lines"] = [round(x / PX, 1) for x in KIT_LINES]
for k in ("drops", "bubbles", "ring_ys", "pipe_rings", "pipe_top", "rib_centre", "rib_lines", "band_centre", "bow", "bow_at", "eye", "cream", "fall_lines", "fall", "straw", "pipe", "duck_at", "flecks", "kit_lines"):
    v = hand[k]
    if isinstance(v, dict):
        Lq.append("F.%s = {%s}" % (k, ", ".join("%s=%s" % (a, json.dumps(b)) for a, b in v.items())))
    else:
        Lq.append("F.%s = %s" % (k, json.dumps(v).replace("[", "{").replace("]", "}")))
targets += "black: 27,23,25\nmari: 233,158,38\nmarid: 178,112,28\nmaril: 245,190,86\npaper: 244,228,208\nglint: 234,232,228\ninkslate: 46,60,84\n"
open("targets.txt", "w").write(targets)
os.makedirs("chunks", exist_ok=True)
open("chunks/00f-fields.lua", "w").write("\n".join(Lq) + "\n")
json.dump(hand, open("points.json", "w"), indent=1)
print("fields written:", os.path.getsize("chunks/00f-fields.lua") // 1024, "KB;", len(targets.splitlines()), "colours")
