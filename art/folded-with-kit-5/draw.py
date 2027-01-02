"""The head of the fifth creature folded with Kit (1 Jan 2027): my head, Kit's middle, my legs.

    uv run -q --no-project --with numpy --with pillow --with opencv-python-headless python draw.py

A goat on New Year's morning, head and neck, facing left: a paper streamer caught on one horn, a little confetti, a
tether rope round its neck. From its shut lips hangs the last leaf of a tear-off calendar, a bite gone from it.
Everything in the picture hangs plumb: the leaf, the beard, the rope, the streamer.

Wrong on purpose: the leaf says 32.

Three things leave my lower edge for Kit: the rope (twisted hemp), the neck (a wide band of hair), the streamer (a
flat paper ribbon).

Nothing here is a photograph: every outline, every guide line and every single stroke is in this file (hand.py lays
them). What a goat is like was looked at first (looking/NOTES.md). The head is my own drawing, built from what
goats' heads are; the first six canvases measured it from one photograph, and the seventh does not (README).
Canvas units, 1000 by 700; the picture is 1500 by 1050
(1.5 px a unit). Writes chunks/00k-by-hand.lua, targets.txt (the colours to mix) and attempts/mock.jpg.
"""
import math
import re
from pathlib import Path

import numpy as np
from PIL import Image

from hand import Drawing, chaikin, resample, P

HERE = Path(__file__).parent
W, H, PX = 1000, 700, 1.5
PAPER = np.array([248, 231, 211], np.float32)
D = Drawing(W, H, seed=2027)
rng = np.random.default_rng(1)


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


TAN = family("t", [(0, (66, 34, 16)), (0.3, (124, 70, 30)), (0.55, (174, 110, 54)), (0.8, (208, 152, 92)), (1, (230, 192, 142))], 9)
BLK = family("k", [(0, (20, 18, 22)), (0.5, (50, 46, 52)), (1, (96, 90, 96))], 5)
PALE = family("p", [(0, (120, 106, 92)), (0.5, (186, 170, 150)), (1, (230, 220, 202))], 5)      # the pale band, the muzzle, the beard
HORN = family("h", [(0, (66, 62, 62)), (0.45, (124, 120, 120)), (0.8, (174, 170, 166)), (1, (212, 208, 198))], 7)
ROPE = family("r", [(0, (100, 70, 34)), (0.5, (176, 138, 80)), (1, (226, 200, 146))], 5)
BLUE = family("b", [(0, (30, 52, 104)), (0.5, (50, 92, 160)), (1, (112, 154, 210))], 4)
WANT.update(ink=(27, 23, 25), white=(244, 241, 235), shade=(198, 192, 190), red=(198, 40, 38), amber=(214, 160, 58), amberd=(146, 94, 30),
            pinkc=(226, 96, 130), yellowc=(238, 196, 66), greenc=(86, 156, 100), earin=(176, 138, 126), earsh=(92, 62, 54),
            backw=(214, 214, 224), edge=(140, 148, 172), print=(70, 64, 66))

# ---------------------------------------------------------------------------------------------------------------
# The head's own frame. Nose tip at (210, 372); L, nose tip to poll, 350; the face line at 45 degrees.
NX, NY, LHEAD = 210.0, 372.0, 350.0
FACE = (math.cos(math.radians(45.0)), -math.sin(math.radians(45.0)))      # nose to poll


def loc(a, b):
    """A place on the head: a along the face line from the nose tip toward the poll, b in from it toward the jaw, in head lengths."""
    return (NX + LHEAD * (a * FACE[0] - b * FACE[1]), NY + LHEAD * (a * FACE[1] + b * FACE[0]))


def hair(x, y, L, w, label, ang, bend=0.0, kind="round", n=5):
    """One lock: from (x, y), L long, going at `ang` (radians; pi/2 is straight down), turning by `bend` on the way."""
    pts, px, py = [], x, y
    for i in range(n + 1):
        pts.append((px, py))
        a = ang + bend * i / n
        px += math.cos(a) * L / n; py += math.sin(a) * L / n
    ws = np.interp(np.linspace(0, 1, n + 1), [0, 0.25, 0.7, 1], [w * 0.8, w, w * 0.7, w * 0.28])
    D.fixed(pts, list(ws), label, kind=kind)


def lerp_poly(pts, y):
    """x of a polyline (given top to bottom) at height y."""
    p = np.asarray(pts, np.float32)
    return float(np.interp(y, p[:, 1], p[:, 0]))


DOWN = math.pi / 2

# ---------------------------------------------------------------------------------------------------------------
# THE NECK: upright, wide as the head is deep; hair in long streams back and down; a black mane along the crest
THROAT = [(497, 430), (499, 470), (506, 520), (505, 585), (512, 645), (527, 706)]
NAPE = [(512, 132), (572, 180), (630, 242), (682, 318), (724, 408), (752, 518), (768, 620), (776, 706)]
neck_outline = THROAT + NAPE[::-1] + [(470, 150), (490, 300)]
NECK_G = [[(530, 150), (610, 270), (672, 420), (712, 580), (735, 710)],
          [(500, 250), (560, 400), (610, 560), (645, 710)],
          [(498, 430), (520, 540), (548, 640), (566, 710)],
          [(497, 440), (505, 560), (522, 710)]]


def neck_tone(x, y):
    xl, xr = lerp_poly(THROAT, max(y, 430)), lerp_poly(NAPE, y)
    u = (x - xl) / max(xr - xl, 1)
    t = 0.80 - 0.62 * abs(u - 0.26) ** 1.15                       # lit from the upper left: lightest a quarter in
    t += 0.07 * math.sin((x * 0.82 - y * 0.57) / 7.5 + 2.0 * math.sin(y / 61.0))   # locks: light and dark streams
    t -= 0.12 * max(0.0, (330 - y) / 200.0)                       # under the ear and the jaw it is darker
    t -= 0.13 * math.exp(-((x - (604 - 0.15 * (y - 300))) / 24.0) ** 2) * min(1.0, max(0.0, (y - 300) / 80.0))    # the hollow beside the neck's long muscle
    t += 0.07 * math.exp(-((x - (644 - 0.15 * (y - 300))) / 22.0) ** 2) * min(1.0, max(0.0, (y - 300) / 80.0))    # and the muscle's lit edge
    return t


D.part(neck_outline, NECK_G, 6.5, TAN, neck_tone, piece=30, taper=True, smooth=2)
# the mane: black along the crest, lying back and down
mane = NAPE + [(758, 706), (748, 620), (730, 522), (700, 414), (658, 328), (606, 254), (552, 198), (500, 156)]
D.part(mane, [NAPE], 5.0, BLK, lambda x, y: 0.35 + 0.3 * math.sin(y / 17.0 + x / 29.0), piece=16, taper=True)
# the fold cuts the neck: strokes there run right to the edge (part() stops a hand's width short of any outline)
for x in np.arange(530, 770, 5.2):
    u = (x - 525) / 250.0
    lab = BLK[1 + int(rng.integers(0, 2))] if u > 0.93 else TAN[int(np.clip(neck_tone(x, 690) * len(TAN), 0, len(TAN) - 1))]
    D.fixed([(x - 7, 676), (x - 3, 690), (x, 703)], [5.5, 6.0, 5.5], lab, kind="round")

# ---------------------------------------------------------------------------------------------------------------
# THE FAR EAR and THE FAR HORN, behind everything of the head
far_ear = [(424, 150), (392, 138), (352, 126), (318, 128), (340, 146), (376, 164), (412, 176)]
D.part(far_ear, [[(420, 162), (320, 130)]], 4.5, TAN, lambda x, y: 0.16 + 0.3 * (y < 0.42 * x - 14), piece=14, taper=True)
HORN_TOP = [(440, 158), (446, 132), (462, 88), (500, 46), (560, 22), (640, 18), (720, 38), (786, 84), (826, 140), (842, 196)]
HORN_BOT = [(526, 158), (520, 132), (534, 104), (580, 82), (648, 80), (716, 100), (772, 142), (812, 186), (842, 196)]
far_top = [(x - 31, y - 14) for x, y in HORN_TOP[1:8]]
HT_ = resample(chaikin(HORN_TOP, 2, False), 6)
far_horn = far_top + [(x - 3, y + 3) for x, y in HORN_TOP[1:8]][::-1]
D.part(far_horn, [[(x - 12, y - 6) for x, y in HORN_TOP[1:8]]], 5.0, HORN, lambda x, y: min(0.6, 0.16 + 0.024 * min(np.hypot(x - a, y - b) for a, b in HT_)) + 0.05 * math.sin(x / 9.0), piece=16)
for f in np.cumsum(rng.uniform(0.05, 0.09, 14)):
    if f < 0.95:
        ft = resample(chaikin(far_top, 2, False), 1.0); q = ft[int(f * (len(ft) - 1))]
        D.fixed([(q[0] + 2, q[1] + 2), (q[0] + 12, q[1] + 11)], [1.4, 2.0], HORN[0], kind="round")
D.one([(x + 4, y + 5) for x, y in far_top[1:6]], [1.6, 2.4, 2.6, 2.4, 1.6], HORN[3], piece=40)

# ---------------------------------------------------------------------------------------------------------------
# THE HEAD: my own drawing of a goat's head in profile, built from what goats' heads are (looking/NOTES.md: a wedge
# on a 45 degree line, 0.67 L deep at the jaw and 0.30 at the mouth, the eye 0.69 L back and 0.2 L in) and from no one
# photograph. The first six canvases took this outline and the face's stripes with a grid from one photograph whose
# licence is CC BY-ND, which I had not read (README). This face is a little dished, with a domed forehead. Its
# markings are a chamoisee's, as the breed has them: a bay face, darker along the top of the nose, one black stripe
# from the eye to the muzzle, a dark nose, pale lips, a pale ring round the eye.
BRIDGE = [loc(0.06, -0.004), loc(0.2, 0.004), loc(0.36, 0.012), loc(0.52, 0.008), loc(0.68, -0.006), loc(0.8, -0.016), loc(0.9, -0.01)]
head_outline = ([(210, 372)] + BRIDGE + [loc(1.0, 0.03), loc(1.07, 0.1), (540, 190), (566, 262), (572, 336), (552, 400), (512, 438),
                (463, 447), (390, 456), (318, 459), (251, 452), (217, 428), (211, 418), (207, 412), (205, 392)])


def depth(x, y):
    """How far a place is from the face line, toward the jaw, in head lengths."""
    return ((x - NX) * (-FACE[1]) + (y - NY) * FACE[0]) / LHEAD


def head_tone(x, y):
    t = 0.74 - 0.55 * depth(x, y) / 0.67
    t += 0.14 * math.exp(-((x - 498) ** 2 + (y - 338) ** 2) / 58.0 ** 2)            # the cheek is round and catches light
    t += 0.06 * math.sin((x * 0.74 + y * 0.67) / 5.5)
    return t


HEAD_G = [[loc(0.02, 0.03), loc(0.5, 0.03), loc(0.98, 0.04)], [loc(0.08, 0.12), loc(0.45, 0.14), loc(0.72, 0.2)],
          [(452, 268), (505, 322), (540, 400)], [(405, 300), (445, 380), (476, 440)], [(330, 340), (372, 402), (402, 452)],
          [(262, 372), (246, 410), (238, 446)], [(470, 180), (530, 230), (560, 300)]]
D.part(head_outline, HEAD_G, 5.0, TAN, head_tone, piece=15, taper=True)

D.dry()
# darker bay along the top of the nose, from the nose to between the horns
top = [(210, 372)] + BRIDGE + [loc(0.9, 0.05), loc(0.7, 0.056), loc(0.5, 0.066), loc(0.3, 0.064), loc(0.13, 0.058)]
D.part(top, [[loc(0.02, 0.03), loc(0.5, 0.03), loc(0.92, 0.02)]], 4.6, TAN, lambda x, y: 0.30 - 1.6 * depth(x, y) + 0.07 * math.sin(y / 9.0), piece=15, taper=True)
# the black stripe, from the front corner of the eye along the face to the muzzle: narrow at the eye, fullest halfway
s_up = [loc(0.64, 0.185), loc(0.5, 0.158), loc(0.36, 0.134), loc(0.24, 0.124), loc(0.15, 0.13)]
s_lo = [loc(0.15, 0.192), loc(0.24, 0.204), loc(0.36, 0.222), loc(0.5, 0.232), loc(0.63, 0.232)]
D.part(s_up + s_lo, [[loc(0.14, 0.16), loc(0.4, 0.18), loc(0.64, 0.21)]], 4.4, BLK, lambda x, y: 0.42 + 0.14 * math.sin(y / 8.0), piece=14, taper=True)
# the nose: dark, and the lips pale
nose = [(210, 372), loc(0.06, -0.004), loc(0.13, 0.02), loc(0.11, 0.09), (240, 394), (214, 403), (205, 392)]
D.part(nose, [[loc(0.0, 0.05), loc(0.12, 0.05)]], 4.2, BLK, lambda x, y: 0.55 - 2.2 * depth(x, y) + 0.1 * math.sin(y / 7.0), piece=12, taper=True)
lips = [(243, 398), (262, 374), (282, 374), (300, 388), (322, 397), (336, 406), (312, 414), (282, 418), (244, 419), (216, 414), (214, 405)]
D.part(lips, [[(336, 407), (280, 400), (218, 410)]], 4.2, PALE, lambda x, y: 0.72 - 0.012 * (y - 380) + 0.08 * math.sin(x / 6.0), piece=12, taper=True)
# the chin and the lower lip are dark brown
chin = [(213, 421), (262, 420), (312, 416), (336, 412), (330, 436), (300, 456), (251, 452), (220, 432)]
D.part(chin, [[(330, 424), (270, 434), (222, 428)]], 4.2, TAN, lambda x, y: 0.22 - 0.006 * (y - 420) + 0.07 * math.sin(x / 6.0), piece=12, taper=True)

# from here on every stroke is the one the sixth canvas had: the random draws go on from where they stood then
import pickle as _pk  # noqa: E402
if (HERE / "attempts/rng-A.pkl").exists():          # without it the later strokes differ a little from the canvas that hangs
    _a = _pk.load(open(HERE / "attempts/rng-A.pkl", "rb"))
    D.rng.bit_generator.state, rng.bit_generator.state = _a[0], _a[1]

# ---------------------------------------------------------------------------------------------------------------
# THE NEAR HORN: starts above the eye and sweeps back, ringed across, one pale line of light along the front keel
horn = HORN_TOP + HORN_BOT[::-1][1:]
HORN_MID = [((a[0] + b[0]) / 2, (a[1] + b[1]) / 2) for a, b in zip(resample(chaikin(HORN_TOP, 2, False), 12)[::4], resample(chaikin(HORN_BOT, 2, False), 12)[::4])]


def horn_tone(x, y):
    top = min(np.hypot(x - a, y - b) for a, b in HORN_TOP_D)
    bot = min(np.hypot(x - a, y - b) for a, b in HORN_BOT_D)
    return 0.30 + 0.5 * bot / max(top + bot, 1) + 0.08 * math.sin(x / 4.3 + y / 5.1)


HORN_TOP_D = resample(chaikin(HORN_TOP, 2, False), 6)
HORN_BOT_D = resample(chaikin(HORN_BOT, 2, False), 6)
D.part(horn, [HORN_TOP, HORN_BOT], 5.4, HORN, horn_tone, piece=13)
D.dry()
# the rings: across, every 11 to 15 units, bowed toward the tip, darker on the base side
top_s = resample(chaikin(HORN_TOP, 2, False), 1.0)
bot_s = resample(chaikin(HORN_BOT, 2, False), 1.0)
ring_at = np.cumsum(rng.uniform(0.024, 0.046, 40)); ring_at = ring_at[ring_at < 0.96]
for i, f in enumerate(ring_at):
    a = top_s[int(f * (len(top_s) - 1))]; b = bot_s[int(f * (len(bot_s) - 1))]
    t_ = np.asarray(top_s[min(int(f * (len(top_s) - 1)) + 6, len(top_s) - 1)]) - a
    t_ = t_ / (np.hypot(*t_) + 1e-6) * 4.0
    m = (a + b) / 2 + t_
    strong = rng.uniform() < 0.4
    D.fixed([tuple(a + (b - a) * 0.05), tuple(m), tuple(a + (b - a) * rng.uniform(0.7, 0.95))], [1.2, 2.4 if strong else 1.6, 1.2], HORN[0] if strong else HORN[2], kind="round")
    if strong:                                                     # a ring is a step: light on the side toward the tip
        D.fixed([tuple(a + (b - a) * 0.1 + t_ * 0.9), tuple(a + (b - a) * 0.4 + t_ * 1.1)], [1.2, 1.6], HORN[6], kind="round")
    D.fixed([tuple(a - (b - a) * 0.01), tuple(a + (b - a) * 0.03)], 3.4, HORN[3], kind="round")      # and a bump on the outline
# the keel's light
D.one([tuple(np.asarray(p) + (3, 7)) for p in HORN_TOP[2:9]], [2.0, 3.0, 3.4, 3.4, 3.0, 2.4, 1.6], HORN[6], piece=40)

# ---------------------------------------------------------------------------------------------------------------
# THE NEAR EAR: from just behind the horn's base, level, back and toward us; we look into its hollow
D.dry()
ear = [(438, 142), (500, 156), (560, 188), (606, 224), (612, 240), (590, 250), (540, 238), (490, 208), (452, 176)]
D.part(ear, [[(440, 150), (520, 180), (606, 236)]], 4.6, TAN, lambda x, y: 0.72 - 0.004 * (x - 440) + 0.08 * math.sin(x / 6.0), piece=14, taper=True)
hollow = [(462, 170), (505, 184), (556, 206), (594, 234), (582, 242), (540, 230), (494, 206), (468, 186)]
D.part(hollow, [[(465, 176), (530, 204), (590, 238)]], 4.0, ["earsh", "earsh", "earin", "earin"], lambda x, y: 0.1 + 0.0062 * (x - 462) + 0.12 * math.sin(x / 9.0), piece=14, taper=True)
D.one([(440, 146), (500, 160), (560, 191), (608, 228)], [3.0, 4.4, 4.4, 3.0], TAN[7], piece=40)                    # the rim catches the light
D.fixed([(464, 173), (492, 190), (520, 204)], [2.6, 3.2, 1.6], "earsh", kind="round")           # the fold at the front of the hollow
for x0, y0, a in ((470, 180, 0.55), (486, 190, 0.5), (505, 198, 0.42), (528, 210, 0.38)):                 # long pale hairs inside the ear
    hair(x0, y0, 34, 2.2, PALE[4], a, 0.1)

# ---------------------------------------------------------------------------------------------------------------
# THE BEARD: grows from under the jaw just behind the chin, paler than the face, and hangs plumb whatever the head
# does. Longest near its front; its rear edge slants up to the throat. Its root is the jaw's own hair, dark at the
# chin and tan behind, turning pale as it goes down (canvas 2: laid as a block with a ruled top, it looked pasted on).
D.dry()
beard_mass = [(296, 452), (360, 459), (420, 456), (458, 446), (446, 500), (420, 556), (392, 606), (362, 640), (344, 628), (326, 590), (310, 530), (300, 480)]
D.part(beard_mass, [[(302, 456), (316, 540), (352, 634)], [(456, 450), (428, 545), (366, 634)], [(372, 458), (362, 600)]], 5.0, PALE,
       lambda x, y: 0.80 - 0.0046 * (x - 300) + 0.10 * math.sin(x / 4.6 + y / 40.0) - 0.0005 * (y - 454), piece=34, taper=True)
# the root, while the mass is wet: the jaw's own hair hanging into it, dark under the chin, tan further back. Wet
# into wet it blends, and there is no seam (canvas 5: "an abrupt, comb-like seam where it meets the jaw").
for x0 in np.cumsum(rng.uniform(4.0, 13.0, 30)) + 288:
    if x0 > 462:
        break
    dark = x0 < 336
    for row in range(2):
        lab = (BLK[int(rng.integers(1, 3))] if dark else TAN[int(rng.integers(1, 4))]) if row == 0 else (BLK[3] if dark else TAN[int(rng.integers(4, 7))])
        hair(x0 + rng.uniform(-3, 3) + 4 * row, 444 + 7 * row + rng.uniform(-3, 3) - 6 * (x0 > 440), rng.uniform(12, 30) + 12 * row, rng.uniform(2.4, 3.6), lab,
             DOWN + rng.uniform(-0.25, 0.25), rng.uniform(-0.2, 0.2))
D.dry()


def beard_len(u):
    """How far down the beard reaches under a place on its root (u 0 at the chin end, 1 at the throat end)."""
    return float(np.interp(u, [0.0, 0.12, 0.34, 0.7, 1.0], [96, 168, 186, 110, 44]))


beard = []
for i in range(46):
    u = rng.uniform(0, 1)
    top = rng.uniform(4, 34)                                        # the locks begin at uneven heights under the root
    beard.append((rng.uniform(0, 1), 298 + 158 * u, 456 + top - 9 * max(0.0, u - 0.75) / 0.25, max(30.0, beard_len(u) * rng.uniform(0.8, 1.0) - top), u))
for k, (_, x0, y0, Lk, u) in enumerate(sorted(beard)):
    lab = PALE[1] if (u > 0.6 and k < 26) else PALE[2] if k < 18 else PALE[3] if k < 30 else PALE[4] if k < 40 else "white"
    lean = (0.3 - u) * -0.2                                        # the locks gather toward the point
    hair(x0, y0, Lk, rng.uniform(3.0, 5.0) if k < 30 else rng.uniform(2.6, 3.8), lab, DOWN + lean + rng.uniform(-0.1, 0.1), bend=rng.uniform(-0.3, 0.3), n=7)
for u, frac in ((0.1, 0.6), (0.3, 0.8), (0.5, 0.86), (0.68, 0.8), (0.88, 0.7)):                            # a few darks between the locks
    hair(298 + 158 * u, 464, beard_len(u) * frac, 1.8, PALE[0], DOWN + (0.3 - u) * -0.2, n=6)
for x0, y0, Lk in ((300, 470, 70), (294, 462, 40), (452, 468, 50), (372, 566, 70), (340, 560, 60)):        # strays
    hair(x0, y0, Lk, 2.2, PALE[2], DOWN + rng.uniform(-0.12, 0.12), rng.uniform(-0.15, 0.15), n=6)

# ---------------------------------------------------------------------------------------------------------------
# THE EYE: far back and high; an amber iris, the pupil a bar that stays level with the ground, a heavy upper lid
EX, EY = loc(0.69, 0.2)
D.part([(EX - 25, EY + 3), (EX - 13, EY - 9), (EX + 6, EY - 11.5), (EX + 25, EY - 4), (EX + 10, EY + 10), (EX - 10, EY + 10)],
       [[(EX - 24, EY), (EX + 24, EY - 1)]], 4.6, ["amberd", "amber", "amber"], lambda x, y: 0.75 - 0.05 * (y - EY + 4), piece=30, smooth=2)
D.dry()
D.fixed([(EX - 10.5, EY + 1.0), (EX + 10.5, EY + 1.0)], [5.0, 5.0], "ink", kind="round")                                                 # the pupil: a bar, level with the ground
D.one([(EX - 23, EY - 2), (EX - 7, EY - 9), (EX + 9, EY - 10), (EX + 24, EY - 5)], [2.4, 4.6, 4.6, 2.4], TAN[3], piece=80)                 # the lid's weight over the iris
D.one([(EX - 28, EY + 4), (EX - 14, EY - 11), (EX + 6, EY - 14), (EX + 27, EY - 5)], [2.0, 3.0, 3.0, 2.0], "ink", piece=80)                # the upper lid
D.one([(EX - 28, EY + 4), (EX - 10, EY + 12), (EX + 10, EY + 12), (EX + 27, EY - 5)], [1.6, 2.2, 2.2, 1.6], "ink", piece=80)               # the lower lid
D.one([(EX - 26, EY - 8), (EX - 8, EY - 18), (EX + 10, EY - 19), (EX + 30, EY - 10)], [1.4, 2.2, 2.2, 1.4], PALE[4], piece=80)             # the brow's light
D.one([(EX - 20, EY + 14), (EX, EY + 17), (EX + 20, EY + 11)], [1.2, 1.8, 1.2], PALE[3], piece=80)                                        # the lower rim's light
D.fixed([(EX - 7.5, EY - 2.0), (EX - 6.0, EY - 1.6)], 2.2, "white", kind="round")                                                        # a light in it

if (HERE / "attempts/rng-B.pkl").exists():
    _b = _pk.load(open(HERE / "attempts/rng-B.pkl", "rb"))
    D.rng.bit_generator.state, rng.bit_generator.state = _b[0], _b[1]

# the nostril, the lips' line, the upper lip's pale edge
D.fixed([(214, 384), (222, 380), (231, 383), (234, 390)], [1.8, 3.2, 3.0, 1.4], BLK[0], kind="round")
D.fixed([(208, 396), (222, 402), (240, 398)], [1.4, 2.0, 1.2], BLK[4], kind="round")
D.fixed([(212, 418), (242, 421), (282, 420), (314, 415), (335, 409)], [2.4, 2.6, 2.4, 2.2, 1.6], "ink", kind="round")
D.fixed([(335, 409), (341, 404)], [1.8, 1.0], "ink", kind="round")                                                                      # the corner turns up: it is pleased

# ---------------------------------------------------------------------------------------------------------------
# THE ROPE: a tether high on the neck, right behind the jaw, knotted under the throat; its end hangs plumb.
# Hemp, three strands laid right-handed: on a hanging rope each strand is a sausage sloping up to the right.
def rope(path, w):
    p = resample(chaikin(path, 2, False), 1.0)
    d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])

    def frame(s):
        i = min(max(int(np.searchsorted(d, s)), 1), len(p) - 2)
        t = p[i + 1] - p[i - 1]; t = t / (np.hypot(*t) + 1e-6)
        nrm = np.array([-t[1], t[0]])
        if nrm[0] + 0.6 * nrm[1] < 0:                               # nrm points to the shadow side: right and down
            nrm = -nrm
        return p[i], t, nrm

    D.one(path, w, ROPE[2], piece=60)
    D.fixed([tuple(frame(s)[0] + frame(s)[2] * 0.30 * w) for s in np.arange(0, d[-1] + 1, 4.0)], w * 0.36, ROPE[1], kind="round")     # a cylinder: its shadow side
    step = 0.62 * w
    for k, s in enumerate(np.arange(step * 0.5, d[-1], step)):
        c, t, nrm = frame(s)
        up = t if t[1] < 0 else -t                                  # along the rope, toward the top of the page
        lo = c + nrm * 0.5 * w + up * 0.34 * w                      # a strand is a sausage sloping up to the right
        hi = c - nrm * 0.5 * w - up * 0.34 * w
        if abs(t[1]) < 0.5:                                         # a turn lying across: slope the other way round it
            lo, hi = c + nrm * 0.5 * w - t * 0.34 * w, c - nrm * 0.5 * w + t * 0.34 * w
        mid = (lo + hi) / 2
        D.fixed([tuple(hi), tuple((hi + mid) / 2), tuple(mid)], [w * 0.26, w * 0.42, w * 0.44], ROPE[4], kind="round")              # its lit half
        D.fixed([tuple(mid), tuple((lo + mid) / 2), tuple(lo)], [w * 0.44, w * 0.40, w * 0.24], ROPE[3] if k % 2 else ROPE[2], kind="round")
        g0, g1 = hi + up * 0.31 * w * (1 if abs(t[1]) >= 0.5 else 0) + t * 0.31 * w * (1 if abs(t[1]) < 0.5 else 0), lo + up * 0.31 * w * (1 if abs(t[1]) >= 0.5 else 0) + t * 0.31 * w * (1 if abs(t[1]) < 0.5 else 0)
        D.fixed([tuple(g0), tuple((g0 + g1) / 2), tuple(g1)], [1.2, 1.8, 1.4], ROPE[0], kind="round")                               # the groove between strands
    for s in np.arange(3, d[-1], 9.0):                              # it is furry
        c, t, nrm = frame(s)
        side = 1 if rng.uniform() < 0.5 else -1
        q = c + nrm * side * 0.5 * w
        D.fixed([tuple(q), tuple(q + nrm * side * rng.uniform(2.0, 4.5) + t * rng.uniform(-3, 3))], [1.2, 1.0], ROPE[1], kind="round")



RW = 20.0
rope([(684, 328), (640, 372), (580, 424), (528, 462), (496, 474)], RW)                    # round the neck, high at the nape, low at the throat
for x0, y0 in ((676, 326), (650, 350), (618, 380), (586, 408), (556, 432), (530, 448)):  # hair lies over its upper edge here and there
    hair(x0 + rng.uniform(-4, 4), y0 - 16, 24, 4.2, TAN[int(np.clip(neck_tone(x0, y0) * 9, 0, 8))], DOWN - 0.5, 0.15)
for x0, y0 in ((690, 318), (682, 326)):                                                   # and the mane over its end: it goes on round behind
    hair(x0 - 8, y0 - 12, 26, 3.4, BLK[1], 1.0, 0.3)
KX = 486.0
rope([(KX + 1, 476), (KX - 1, 560), (KX + 1, 640), (KX, 704)], RW)                       # the end hangs through the fold
# the knot: three turns wrapped round the hanging end, each a short length of the same rope lying across
D.fixed([(KX - 19, 476), (KX - 21, 492), (KX - 19, 510)], [6, 8, 6], ROPE[0], kind="round")                 # the dark between the turns and the end
D.fixed([(KX + 19, 476), (KX + 21, 492), (KX + 19, 510)], [6, 8, 6], ROPE[0], kind="round")
for yk in (474.0, 491.0, 508.0):
    rope([(KX - 21, yk + 2.5), (KX - 8, yk - 1.5), (KX + 8, yk - 1.5), (KX + 21, yk + 2.5)], RW * 0.84)

# ---------------------------------------------------------------------------------------------------------------
# THE LEAF of a tear-off day calendar, held in shut lips at the very front, hanging straight down, a bite gone
D.dry()
LO = np.array([170.0, 432.0])                       # the leaf's own frame: its upper left corner, across, down
LEX = np.array([0.985, -0.045]); LEY = np.array([0.03, 1.0])
LWID, LLEN = 112.0, 178.0


def lf(u, v):
    """A place on the leaf (u across 0..1, v down 0..1) -> canvas."""
    q = LO + LEX * (u * LWID) + LEY * (v * LLEN)
    return (float(q[0]), float(q[1]))


def scallop(a, b, depth=0.055, n=5):
    """A tooth mark: an arc from a to b (leaf units) bowed into the page."""
    a, b = np.asarray(a, np.float32), np.asarray(b, np.float32)
    nrm = np.array([-(b - a)[1], (b - a)[0]]); nrm = nrm / (np.hypot(*nrm) + 1e-6)
    return [tuple(a + (b - a) * f + nrm * depth * math.sin(math.pi * f)) for f in np.linspace(0, 1, n)]


BITE_UV = scallop((0.60, -0.05), (0.69, 0.09))[:-1] + scallop((0.69, 0.09), (0.81, 0.20))[:-1] + scallop((0.81, 0.20), (0.93, 0.27))[:-1] + scallop((0.93, 0.27), (1.0, 0.36))
bite = [lf(u, v) for u, v in BITE_UV]
SHOULDER = [lf(0.0, 0.14), lf(0.10, 0.07), lf(0.22, 0.015), lf(0.36, -0.05)]              # from its left edge up to the lips' front
leaf_outline = SHOULDER + [lf(0.48, -0.07), lf(0.60, -0.05)] + bite[1:] + [lf(1.0, 0.9), lf(0.9, 1.0), lf(0.0, 1.0)]
D.part(leaf_outline, [[lf(0.5, 0.0), lf(0.5, 1.0)]], 7.0, "white", piece=40, smooth=0)
# its shadow side and the crumple where it is gripped
D.part([lf(0.0, 0.14), lf(0.12, 0.07), lf(0.1, 1.0), lf(0.0, 1.0)], [[lf(0.05, 0.1), lf(0.05, 1.0)]], 6.0, "shade", piece=40, smooth=0)
for a, b in ((lf(0.40, -0.04), lf(0.10, 0.12)), (lf(0.44, -0.05), lf(0.26, 0.11)), (lf(0.48, -0.06), lf(0.44, 0.11)), (lf(0.54, -0.05), lf(0.58, 0.08))):      # folds run out from the grip
    D.fixed([a, b], [2.0, 1.0], "shade", kind="round")
# the dog-ear: the lower right corner folded forward
D.part([lf(1.0, 0.9), lf(0.9, 1.0), lf(0.9, 0.9)], [[lf(0.92, 0.92), lf(0.98, 0.98)]], 4.0, "shade", piece=20, smooth=0)
D.dry()
# the edges, so that white paper on cream paper is seen
edge_pts = [lf(0.36, -0.05), lf(0.22, 0.015), lf(0.10, 0.07), lf(0.0, 0.14), lf(0.0, 1.0), lf(0.9, 1.0), lf(1.0, 0.9), lf(1.0, 0.36)]
for a, b in zip(edge_pts[:-1], edge_pts[1:]):
    D.fixed([a, b], 1.5, "edge", kind="round")
D.fixed(bite, 1.6, "edge", kind="round")
D.fixed([lf(0.9, 1.0), lf(0.9, 0.9), lf(1.0, 0.9)], 1.4, "edge", kind="round")

# what is printed on it. A stroke font: (smooth?, points in a unit box)
GLY = {
    "D": [(0, [(0, 0), (0, 1)]), (1, [(0, 0), (0.55, 0), (0.95, 0.3), (0.95, 0.7), (0.55, 1), (0, 1)])],
    "E": [(0, [(0.9, 0), (0, 0), (0, 1), (0.9, 1)]), (0, [(0, 0.5), (0.7, 0.5)])],
    "C": [(1, [(0.95, 0.2), (0.6, 0), (0.25, 0.05), (0, 0.35), (0, 0.65), (0.25, 0.95), (0.6, 1), (0.95, 0.8)])],
    "M": [(0, [(0, 1), (0, 0), (0.5, 0.6), (1, 0), (1, 1)])],
    "B": [(0, [(0, 0), (0, 1)]), (1, [(0, 0), (0.6, 0), (0.85, 0.2), (0.6, 0.48), (0, 0.48)]), (1, [(0.6, 0.48), (0.95, 0.72), (0.65, 1), (0, 1)])],
    "R": [(0, [(0, 1), (0, 0)]), (1, [(0, 0), (0.6, 0), (0.9, 0.22), (0.6, 0.5), (0, 0.5)]), (0, [(0.45, 0.5), (0.95, 1)])],
    "F": [(0, [(0.9, 0), (0, 0), (0, 1)]), (0, [(0, 0.5), (0.65, 0.5)])],
    "I": [(0, [(0.5, 0), (0.5, 1)])],
    "A": [(0, [(0, 1), (0.5, 0), (1, 1)]), (0, [(0.22, 0.62), (0.78, 0.62)])],
    "Y": [(0, [(0, 0), (0.5, 0.5), (1, 0)]), (0, [(0.5, 0.5), (0.5, 1)])],
    "3": [(1, [(0.08, 0.14), (0.4, 0.0), (0.78, 0.06), (0.9, 0.26), (0.72, 0.44), (0.42, 0.5)]), (1, [(0.42, 0.5), (0.78, 0.56), (0.95, 0.76), (0.8, 0.95), (0.42, 1.0), (0.05, 0.86)])],
    "2": [(1, [(0.08, 0.24), (0.25, 0.05), (0.55, 0.0), (0.85, 0.12), (0.9, 0.34), (0.7, 0.56), (0.05, 1.0)]), (0, [(0.05, 1.0), (0.95, 1.0)])],
}


def write(text, u0, v0, cw, chh, gap, w, label):
    """Letters on the leaf: u0, v0 the first letter's upper left; cw, chh a letter's width and height (leaf units 0..1)."""
    u = u0
    for ch in text:
        for smooth, pts in GLY.get(ch, []):
            q = [lf(u + a * cw, v0 + b * chh) for a, b in pts]
            if smooth:
                D.one(q, w, label, piece=200)
            else:
                D.fixed(q, w, label, kind="round")
        u += cw + gap


write("DECEMBE", 0.16, 0.13, 0.058, 0.07, 0.024, 1.5, "print")
D.fixed([lf(0.734, 0.165), lf(0.734, 0.20)], 1.5, "print", kind="round")      # what the bite left of the R
write("32", 0.17, 0.30, 0.27, 0.40, 0.09, 9.5, "red")
write("FRIDAY", 0.26, 0.80, 0.058, 0.07, 0.024, 1.5, "print")
D.fixed([lf(0.14, 0.25), lf(0.84, 0.25)], 1.2, "print", kind="round")
D.fixed([lf(0.14, 0.76), lf(0.86, 0.76)], 1.2, "print", kind="round")
# the upper lip comes down over the leaf's top: it is in the mouth
D.fixed([(206, 410), (218, 420), (246, 424), (284, 422)], [2.0, 3.4, 3.2, 2.0], BLK[1], kind="round")
D.fixed([(212, 419), (244, 423), (284, 421), (314, 415)], [2.0, 2.2, 2.0, 1.6], "ink", kind="round")

# ---------------------------------------------------------------------------------------------------------------
# THE STREAMER: a flat paper ribbon thrown over the horn the night before. Deep blue on its face, pale on its back.
# It goes over the horn twice with a swag between; one end is short and coils; the other hangs through the fold,
# nearly straight, turning over now and then. (Canvas 2: hung plumb in separate lengths, a cold looker took it for
# "a big blue exclamation mark" and another called it "broken and stiff".) Each length is laid whole in the pale
# back first, and the face goes over it where the face is toward us: no gaps, and a turn is a pale lozenge.
# (Canvas 3: the face, laid with the flat brush, ended in blunt caps, a dark tube pushed into a pale one. Canvas 4:
# each stretch drawn to a point at the turn broke the ribbon into sticks joined by threads.) So: the pale band is
# whole, and the face over it is laid with the round brush, which can be drawn to a point where it turns away.
SW = 15.0
D.dry()
LENGTHS = []


def ribbon(path, twists=(), face_first=True):
    p = resample(chaikin(path, 3, False), 3.0)
    d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])
    D.fixed([tuple(q) for q in p], SW, BLUE[3], kind="flat")
    D.fixed([tuple(q) for q in p], SW * 0.8, BLUE[3], kind="round")          # twice: one coat was streaky
    tn = np.gradient(p, axis=0); tn = tn / (np.hypot(tn[:, 0], tn[:, 1])[:, None] + 1e-6)
    nr = np.stack([-tn[:, 1], tn[:, 0]], 1)
    for sgn in (-1, 1):
        D.fixed([tuple(q + n_ * sgn * SW * 0.47) for q, n_ in zip(p, nr)], 1.3, "edge", kind="round")
    LENGTHS.append((p, d, nr, [f * d[-1] for f in twists], face_first))


def faces():
    for p, d, nr, tw, face in LENGTHS:
        bounds = [0.0] + tw + [float(d[-1])]
        for a, b in zip(bounds[:-1], bounds[1:]):
            if face:
                lo = a + (9.0 if a > 0 else 0.0); hi = b - (9.0 if b < d[-1] else 0.0)
                m = (d >= lo) & (d <= hi)
                D.fixed([tuple(q) for q in p[m]], SW * 1.02, BLUE[1], kind="round")
                for is_turn, at, sgn in ((a > 0, a, 1.0), (b < d[-1], b, -1.0)):             # a big brush cannot come to a point: two smaller ones do
                    if is_turn:
                        pt = lambda off: tuple(p[int(np.argmin(np.abs(d - (at + sgn * off))))])
                        D.fixed([pt(14), pt(9), pt(4)], [SW * 0.8, SW * 0.62, SW * 0.44], BLUE[1], kind="round")
                        D.fixed([pt(8), pt(4), pt(0)], [SW * 0.46, SW * 0.28, 1.3], BLUE[1], kind="round")
                D.fixed([tuple(q + n_ * SW * 0.24) for q, n_ in zip(p[m][2:-2], nr[m][2:-2])], 1.6, BLUE[2], kind="round")
            face = not face


# the short end: over the top of the horn, down in front of it, and a coil at its free end
ribbon([(613, 16), (612, 50), (606, 84), (599, 102)])
# the swag: comes out under the horn, hangs in the open, and goes up behind the horn again
ribbon([(625, 84), (633, 132), (661, 190), (706, 222), (752, 205), (781, 174), (791, 158)], twists=(0.5,))
# the long end: over the top again, down in front of the horn, and on down through the fold
ribbon([(805, 104), (808, 160), (803, 262), (811, 380), (804, 500), (810, 616), (806, 706)], twists=(0.3, 0.66))
D.dry()
faces()
# the short end's free length is a corkscrew, as a paper streamer's is: the back halves of its turns first, pale,
# then the front halves, dark, each crossing from left to right as it comes down
HX, HY0, PITCH, TURNS = 609.0, 102.0, 23.0, 4.0


def helix(th):
    r = 10.5 - 4.0 * th / (TURNS * 2 * math.pi)
    return (HX + r * math.sin(th), HY0 + PITCH * th / (2 * math.pi))


for k in range(int(TURNS)):
    th = np.linspace(math.pi / 2, 3 * math.pi / 2, 9) + k * 2 * math.pi
    D.fixed([helix(t) for t in th], [4.0, 6.0, 7.5, 8.0, 8.0, 8.0, 7.5, 6.0, 4.0], BLUE[3], kind="round")
for k in range(int(TURNS) + 1):
    th = np.linspace(-math.pi / 2, math.pi / 2, 9) + k * 2 * math.pi
    D.fixed([helix(t) for t in th], [4.5, 7.0, 9.0, 9.5, 9.5, 9.5, 9.0, 7.0, 4.5], BLUE[1], kind="round")
# where it lies on top of the horn, seen edge on
D.fixed([(607, 15), (614, 12), (622, 16)], [3.0, 4.0, 3.0], BLUE[0], kind="round")
D.fixed([(798, 101), (805, 98), (813, 106)], [3.0, 4.0, 3.0], BLUE[0], kind="round")

# ---------------------------------------------------------------------------------------------------------------
# CONFETTI from the night before: on the horn, the head, the mane; a few still coming down. None in Kit's rows.
for x0, y0, lab in ((548, 30, "pinkc"), (606, 21, "yellowc"), (668, 26, "greenc"), (742, 58, "pinkc"), (486, 66, "yellowc"),
                    (902, 88, "pinkc"), (928, 210, "yellowc"), (880, 352, "greenc"), (120, 150, "yellowc"), (82, 300, "pinkc"), (300, 84, "greenc"), (936, 470, BLUE[2]),
                    (150, 62, "pinkc"), (236, 196, BLUE[2]), (742, 292, "yellowc"), (952, 590, "pinkc"), (60, 560, "greenc"), (880, 520, "yellowc"), (400, 40, BLUE[2])):
    a = rng.uniform(0, math.pi)
    D.fixed([(x0 - 1.6 * math.cos(a), y0 - 1.6 * math.sin(a)), (x0 + 1.6 * math.cos(a), y0 + 1.6 * math.sin(a))], 6.4, lab, kind="round")

# ---------------------------------------------------------------------------------------------------------------
# single hairs that break the outlines: the throat's fringe, the poll, the jaw, the chin's whiskers
for y0 in np.cumsum(rng.uniform(7.0, 24.0, 30)) + 440:            # the throat's fringe: uneven, mostly the neck's own tan
    if y0 > 700:
        break
    if abs(y0 - 491) < 30:                       # the knot sits here
        continue
    x0 = lerp_poly(THROAT, y0)
    lab = PALE[3] if rng.uniform() < 0.3 else TAN[int(rng.integers(5, 8))]
    hair(x0 + 4, y0, rng.uniform(10, 28), rng.uniform(2.2, 3.4), lab, DOWN + rng.uniform(0.1, 0.45), 0.2)
for x0, y0 in ((470, 128), (482, 124), (496, 128), (508, 134)):
    hair(x0, y0, 22, 3.0, TAN[5], -0.5 + rng.uniform(-0.3, 0.3), 0.6)
for x0, y0 in ((214, 430), (222, 438), (234, 446), (250, 452)):
    hair(x0, y0, 14, 1.3, PALE[1], DOWN + 0.9, -0.2)
for y0 in np.arange(150, 690, 22.0):             # the mane's edge, lifted
    x0 = lerp_poly(NAPE, y0)
    hair(x0 - 6, y0 - 8, 16, 2.6, BLK[1], 0.9 + rng.uniform(-0.2, 0.2), 0.3)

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
(HERE / "attempts").mkdir(exist_ok=True)
Image.fromarray(mock).resize((W, H), Image.LANCZOS).save(HERE / "attempts/mock.jpg", quality=90)
n = [s for s in D.strokes if "dry" not in s]
used = set(s["k"] for s in n)
print("loads of the brush:", len(n), "| mixes:", len(used), "| colours wanted:", len(WANT), "| unused:", sorted(set(WANT) - used))
