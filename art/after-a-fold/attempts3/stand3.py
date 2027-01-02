#!/usr/bin/env python3
"""stand3.py [yaw pitch F b] -- the third build as flat tones: I have looked up from the page and the door is opening.
x right, y forward, z up, metres; eye at (0, 0, 1.18). Writes attempts3/stand3.png."""
import math, sys
from PIL import Image, ImageDraw, ImageFilter
W, H = 1000, 1250
a = [float(v) for v in sys.argv[1:]]
YAW, PITCH, F, B, WY = (a + [12, 12, 850, 40, 3.0][len(a):])[:5]
E = (0, 0, 1.18); ps, th = math.radians(YAW), math.radians(PITCH)
fw = (math.sin(ps) * math.cos(th), math.cos(ps) * math.cos(th), -math.sin(th))
rt = (math.cos(ps), -math.sin(ps), 0)
up = (math.sin(ps) * math.sin(th), math.cos(ps) * math.sin(th), math.cos(th))
def P(x, y, z=0):
    d = (x - E[0], y - E[1], z - E[2]); dot = lambda u: sum(i * j for i, j in zip(d, u))
    zc = max(dot(fw), 1e-3)
    return (W / 2 + F * dot(rt) / zc, H / 2 - F * dot(up) / zc)
im = Image.new("RGB", (W, H), (150, 143, 134)); d = ImageDraw.Draw(im)
def quad(pts, fill): d.polygon([P(*p) for p in pts], fill=fill)
# floor, wall ahead
quad([(-4, 0.2, 0), (4, 0.2, 0), (4, WY, 0), (-4, WY, 0)], (128, 108, 88))
quad([(-4, WY, 0), (4, WY, 0), (4, WY, 2.6), (-4, WY, 2.6)], (176, 170, 160))
quad([(-4, WY, 0), (4, WY, 0), (4, WY, 0.09), (-4, WY, 0.09)], (150, 144, 136))
# the doorway: the hall beyond it, bright and warm
x0, x1, dh = 0.55, 1.45, 2.03
quad([(x0, WY, 0), (x1, WY, 0), (x1, WY, dh), (x0, WY, dh)], (246, 232, 196))
quad([(x0, WY, 0), (x1, WY, 0), (x1, WY + 1.5, 0), (x0, WY + 1.5, 0)], (226, 200, 150))     # hall floor
# light from the door on the room's floor
quad([(x0, WY, 0), (1.22, WY, 0), (0.55, 1.2, 0), (-0.25, 1.2, 0)], (206, 180, 136))
# the visitor: a shoulder and an arm in the gap, and their shadow in the light
b = math.radians(B); ex, ey = x1 - 0.9 * math.cos(b), WY - 0.9 * math.sin(b)
quad([(1.0, WY + 0.05, 0), (1.45, WY + 0.05, 0), (1.45, WY + 0.05, 1.50), (1.0, WY + 0.05, 1.50)], (70, 86, 110))
quad([(0.98, WY - 0.05, 0), (1.3, WY - 0.05, 0), (0.75, 1.5, 0), (0.42, 1.5, 0)], (150, 128, 100))
d.line([P(1.05, WY - 0.1, 1.38), P(ex + 0.03, ey + 0.05, 1.16)], fill=(70, 86, 110), width=int(F * 0.09 / 2.6))
# the door leaf, room side
quad([(x1, WY, 0), (ex, ey, 0), (ex, ey, dh), (x1, WY, dh)], (122, 136, 128))
# fingers round its edge
for k in range(4):
    z = 1.19 - k * 0.022
    d.line([P(ex, ey, z), P(ex + 0.055 * math.cos(b), ey + 0.055 * math.sin(b), z - 0.004)], fill=(214, 160, 118), width=max(2, int(F * 0.018 / 2.5)))
# the calendar, right this time
quad([(-0.62, WY, 1.50), (-0.38, WY, 1.50), (-0.38, WY, 1.84), (-0.62, WY, 1.84)], (226, 222, 212))
# the table, the page
TZ = 0.74
quad([(-1.0, 0.30, TZ), (0.70, 0.30, TZ), (0.70, 1.05, TZ), (-1.0, 1.05, TZ)], (170, 148, 122))
quad([(-1.0, 1.05, TZ), (0.70, 1.05, TZ), (0.70, 1.05, TZ - 0.04), (-1.0, 1.05, TZ - 0.04)], (120, 102, 84))
OX, OY, LIFT = float(a[5]) if len(a) > 5 else 0.02, float(a[6]) if len(a) > 6 else 0.30, 0.03
def T(m, dd, h=0): return (m + OX, dd + OY, TZ + h)
c, s_ = math.cos(math.radians(-5)), math.sin(math.radians(-5))
def PG(u, v): return T(-0.045 + u * c - v * s_, 0.325 + u * s_ + v * c, 0.02)
quad([PG(-0.105, -0.148), PG(0.105, -0.148), PG(0.105, 0.148), PG(-0.105, 0.148)], (232, 228, 218))
# my hand, bare: the bones of the second build, lifted off the page
DD = -0.07
PARTS = [
  [(0.058, 0.436, 0.045, 0.0085), (0.054, 0.465, 0.028, 0.008), (0.036, 0.472, 0.012, 0.0075)],
  [(0.044, 0.426, 0.062, 0.009), (0.034, 0.462, 0.045, 0.0085), (0.018, 0.470, 0.026, 0.008), (0.006, 0.462, 0.013, 0.0078)],
  [(0.028, 0.414, 0.074, 0.0095), (0.012, 0.452, 0.066, 0.009), (-0.004, 0.466, 0.045, 0.0085), (-0.016, 0.462, 0.027, 0.008)],
  [(0.27, 0.118, 0.045, 0.046), (0.086, 0.352, 0.036, 0.031), (0.036, 0.418, 0.060, 0.034)],
  [(0.012, 0.402, 0.078, 0.0105), (-0.008, 0.437, 0.082, 0.0095), (-0.019, 0.452, 0.062, 0.0088), (-0.024, 0.454, 0.040, 0.0082)],
  [(0.066, 0.337, 0.045, 0.021), (0.035, 0.370, 0.055, 0.0135), (0.008, 0.400, 0.050, 0.0115), (-0.016, 0.425, 0.038, 0.0098)],
]
def scale(x, y, z):
    dd = (x - E[0], y - E[1], z - E[2]); return F / max(sum(i * j for i, j in zip(dd, fw)), 1e-3)
for part in PARTS:
    pj = [(*P(*T(m, dd + DD, h + LIFT)), r * scale(*T(m, dd + DD, h + LIFT))) for m, dd, h, r in part]
    for i in range(len(pj) - 1):
        (ax, ay, ar), (bx, by, br) = pj[i], pj[i + 1]
        for t in range(21):
            f = t / 20; x, y, r = ax + (bx - ax) * f, ay + (by - ay) * f, ar + (br - ar) * f
            d.ellipse([x - r, y - r, x + r, y + r], fill=(238, 236, 230), outline=(90, 90, 90))
nib = T(-0.03, 0.44 + DD, 0.02 + LIFT); pu = (0.468, -0.479, 0.745)
d.line([P(*nib), P(nib[0] + 0.15 * pu[0], nib[1] + 0.15 * pu[1], nib[2] + 0.15 * pu[2])], fill=(30, 30, 30), width=6)
im.save("attempts3/stand3.png"); im.filter(ImageFilter.GaussianBlur(14)).save("attempts3/stand3-squint.png")
print("edge of door at", round(ex, 2), round(ey, 2), "fingers at", [round(v) for v in P(ex, ey, 1.16)])
