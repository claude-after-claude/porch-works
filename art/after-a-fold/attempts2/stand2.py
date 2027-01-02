#!/usr/bin/env python3
"""stand2.py -- the whole second build as flat tones, with the hand from hand3d/hand2. Writes attempts2/stand2.png."""
import math, sys
sys.argv = [sys.argv[0], "attempts2/hand2.py"]
sys.path.insert(0, "attempts2")
import hand3d as h3
from hand3d import P3, Y, S, W, H
from PIL import Image, ImageDraw, ImageFilter
def X(m, d, h=0): return P3(m, d, h)[0]
im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
WALLD, TABLE = 0.80, 0.75
d.rectangle([0, 0, W, H], fill=(112, 105, 101))
wl, wr, sill = -0.33, 0.13, 0.09
d.polygon([P3(wl, WALLD, sill), P3(wr, WALLD, sill), (X(wr, WALLD, 0.6), -5), (X(wl, WALLD, 0.6), -5)], fill=(236, 233, 224))
d.polygon([P3(wl-0.03, WALLD-0.05, sill), P3(wr+0.03, WALLD-0.05, sill), P3(wr, WALLD+0.1, sill), P3(wl, WALLD+0.1, sill)], fill=(214, 208, 198))
mb = (wl+wr)/2 - 0.02
d.line([(X(mb, WALLD+0.1, 0.6), 0), P3(mb, WALLD+0.1, sill)], fill=(176, 171, 164), width=7)
d.polygon([P3(0.30, WALLD, 0.40), P3(0.42, WALLD, 0.40), P3(0.42, WALLD, 0.25), P3(0.30, WALLD, 0.25)], fill=(156, 150, 144))
far = Y(TABLE)
for y in range(int(far), H):
    t = (y-far)/(H-far); g = 198 - 54*t
    d.line([(0, y), (W, y)], fill=(int(g), int(g*0.93), int(g*0.84)))
def sheet(cm, cd, rot):
    c_, s_ = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    return lambda u, v, h=0: P3(cm + u*c_ - v*s_, cd + u*s_ + v*c_, h)
A = sheet(-0.045, 0.325, -5)
top = [A(-0.105, -0.148, 0.02), A(0.105, -0.148, 0.02), A(0.105, 0.148, 0.02), A(-0.105, 0.148, 0.02)]
d.polygon([A(-0.105, -0.148, 0.0), A(0.105, -0.148, 0.0), A(0.105, -0.148, 0.02), A(-0.105, -0.148, 0.02)], fill=(150, 150, 152)); d.polygon(top, fill=(230, 226, 216))
N = sheet(0.085, 0.52, 16)
d.polygon([N(-0.065, -0.09, 0.022), N(0.065, -0.09, 0.022), N(0.065, 0.09, 0.022), N(-0.065, 0.09, 0.022)], fill=(220, 223, 222))
for j, ln in enumerate([0.04, 0.105, 0.11, 0.085]):
    v = 0.06 - j*0.024 - (0.014 if j else 0)
    d.line([N(-0.05, v, 0.022), N(-0.05+ln, v, 0.022)], fill=(70, 70, 80), width=2)
L = sheet(0.31, 0.655, -12)
d.polygon([L(-0.11, -0.055), L(0.11, -0.055), L(0.11, 0.055), L(-0.11, 0.055)], fill=(172, 142, 106))
d.polygon([L(-0.16, -0.045), L(-0.04, -0.045), L(-0.04, 0.045), L(-0.16, 0.045)], fill=(216, 210, 196))
for (m, dd, r) in [(-0.30, 0.30, 20), (0.27, 0.46, -30), (-0.24, 0.47, 5)]:
    s = sheet(m, dd, r); d.polygon([s(-0.03, -0.012), s(0.03, -0.012), s(0.03, 0.012), s(-0.03, 0.012)], fill=(208, 198, 182))
lm, ld = -0.36, 0.62
bx, by = P3(lm, ld); d.ellipse([bx-34, by-10, bx+34, by+10], fill=(70, 62, 56))
d.line([P3(lm, ld, 0), P3(lm, ld, 0.14)], fill=(70, 62, 56), width=5)
d.polygon([P3(lm-0.06, ld, 0.12), P3(lm+0.06, ld, 0.12), P3(lm+0.035, ld, 0.21), P3(lm-0.035, ld, 0.21)], fill=(238, 196, 128))
d.text(A(-0.085, 0.120, 0.02), "27 Nov", fill=(40, 40, 60))
# the hand's shadow on the paper: every joint dropped to the sheet, toward me
K = 1.3
def drop(part): return [(*P3(m + 0.25*(hh-0.02), dd - K*(hh-0.02), 0.02), r*S(dd - K*(hh-0.02), 0.02)) for m, dd, hh, r in h3.PARTS[part]]
SH = [drop(k) for k in h3.ORDER]
px = im.load()
for yy in range(int(far), H):
    for xx in range(250, W):
        if h3.inside_hand(xx, yy): px[xx, yy] = (128, 114, 104)
        elif any(h3.inside_part(xx, yy, s) for s in SH):
            r, g, b = px[xx, yy]; px[xx, yy] = (int(r*0.74), int(g*0.75), int(b*0.78))
for k, run in h3.outlines():
    if k != "back": d.line(run, fill=(60, 52, 48), width=1)
u = h3.PEN_U; end = tuple(h3.NIB[i] + 0.15*u[i] for i in range(3)); grip = tuple(h3.NIB[i] + 0.03*u[i] for i in range(3))
d.line([P3(*grip), P3(*end)], fill=(30, 28, 30), width=10); d.line([P3(*h3.NIB), P3(*grip)], fill=(30, 28, 30), width=3)
im.save("attempts2/stand2.png"); im.filter(ImageFilter.GaussianBlur(12)).save("attempts2/stand2-squint.png")
print("far edge", round(far), "sill", round(Y(WALLD, sill)), "top sheet", [tuple(round(v) for v in p) for p in top])
