#!/usr/bin/env python3
"""stand.py  -- where I sit for the second build, as flat tones. Canvas 1000 x 1250. Eye 42 cm above the table at its
near edge, looking 30 degrees down; the table is 75 cm deep and stands against a wall with a window in it."""
import math, sys
from PIL import Image, ImageDraw, ImageFilter
W, H, F, EYE, P = 1000, 1250, 700, 0.42, math.radians(30)
def Y(d, h=0): return H/2 - F*math.tan(math.atan2(h-EYE, d) + P)
def S(d, h=0): return F/(d*math.cos(P) + (EYE-h)*math.sin(P))
def X(m, d, h=0): return W/2 + m*S(d, h)
def P3(m, d, h=0): return (X(m, d, h), Y(d, h))
def spline(pts, n=14, closed=True):
    out = []; N = len(pts)
    for i in range(N if closed else N-1):
        p0, p1, p2, p3 = pts[(i-1) % N], pts[i], pts[(i+1) % N], pts[(i+2) % N]
        for k in range(n):
            t = k/n
            out.append(tuple(0.5*((2*p1[j]) + (-p0[j]+p2[j])*t + (2*p0[j]-5*p1[j]+4*p2[j]-p3[j])*t*t + (-p0[j]+3*p1[j]-3*p2[j]+p3[j])*t**3) for j in (0, 1)))
    return out
SC = 1
im = Image.new("RGB", (W, H), (116, 108, 104)); d = ImageDraw.Draw(im)
WALLD = 0.80
# the wall, the window, the sill
d.rectangle([0, 0, W, Y(0.75)], fill=(112, 105, 101))
wl, wr, sill = -0.36, 0.22, 0.10
d.polygon([P3(wl, WALLD, sill), P3(wr, WALLD, sill), (X(wr, WALLD, 0.8), -5), (X(wl, WALLD, 0.8), -5)], fill=(236, 233, 224))
d.polygon([P3(wl-0.03, WALLD-0.05, sill), P3(wr+0.03, WALLD-0.05, sill), P3(wr, WALLD+0.1, sill), P3(wl, WALLD+0.1, sill)], fill=(214, 208, 198))
xb = X((wl+wr)/2, WALLD+0.1, 0.4); d.line([(xb, 0), (X((wl+wr)/2, WALLD+0.1, sill), Y(WALLD+0.1, sill))], fill=(170, 165, 158), width=7)
# the calendar on the wall
c = [P3(0.36, WALLD, 0.44), P3(0.50, WALLD, 0.44), P3(0.50, WALLD, 0.26), P3(0.36, WALLD, 0.26)]
d.polygon(c, fill=(158, 152, 146))
# the table
far, near = Y(0.75), H
for y in range(int(far), H):
    t = (y-far)/(H-far); g = 196 - 52*t
    d.line([(0, y), (W, y)], fill=(int(g), int(g*0.93), int(g*0.84)))
# the stack and its top sheet
def sheet(cm, cd, rot, w=0.21, l=0.297):
    c_, s_ = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    return lambda u, v, h=0: P3(cm + u*c_ - v*s_, cd + u*s_ + v*c_, h)
A = sheet(-0.05, 0.37, -4)
top = [A(-0.105, -0.148, 0.02), A(0.105, -0.148, 0.02), A(0.105, 0.148, 0.02), A(-0.105, 0.148, 0.02)]
edge = [A(-0.105, -0.148, 0.0), A(0.105, -0.148, 0.0), A(0.105, -0.148, 0.02), A(-0.105, -0.148, 0.02)]
d.polygon(edge, fill=(150, 150, 152)); d.polygon(top, fill=(230, 226, 216))
# the note addressed to me, askew over the stack's far end
N = sheet(0.07, 0.56, 14, 0.13, 0.18)
d.polygon([N(-0.065, -0.09, 0.022), N(0.065, -0.09, 0.022), N(0.065, 0.09, 0.022), N(-0.065, 0.09, 0.022)], fill=(222, 224, 222))
for j, ln in enumerate([0.035, 0.11, 0.11, 0.09]):
    v = 0.06 - j*0.022 - (0.012 if j else 0)
    d.line([N(-0.05, v, 0.022), N(-0.05+ln, v, 0.022)], fill=(70, 70, 80), width=2)
# the letter at the far edge
L = sheet(0.33, 0.66, -12)
d.polygon([L(-0.11, -0.055), L(0.11, -0.055), L(0.11, 0.055), L(-0.11, 0.055)], fill=(172, 142, 106))
d.polygon([L(-0.16, -0.045), L(-0.04, -0.045), L(-0.04, 0.045), L(-0.16, 0.045)], fill=(216, 210, 196))
# slips where things were
for (m, dd, r) in [(-0.33, 0.33, 20), (0.30, 0.47, -30), (-0.26, 0.50, 5)]:
    s = sheet(m, dd, r); d.polygon([s(-0.03, -0.012), s(0.03, -0.012), s(0.03, 0.012), s(-0.03, 0.012)], fill=(206, 196, 180))
# the lamp nobody put out
lm, ld = -0.40, 0.63
d.ellipse([X(lm, ld)-40, Y(ld)-12, X(lm, ld)+40, Y(ld)+12], fill=(70, 62, 56))
d.line([P3(lm, ld, 0), P3(lm, ld, 0.2)], fill=(70, 62, 56), width=6)
sh = [P3(lm-0.075, ld, 0.17), P3(lm+0.075, ld, 0.17), P3(lm+0.045, ld, 0.3), P3(lm-0.045, ld, 0.3)]
d.polygon(sh, fill=(238, 196, 128))
# the date, written
d.text(A(-0.085, 0.118, 0.02), "27 Nov", fill=(40, 40, 60))
# MY HAND: bare ground. Outline in canvas units.
T = (455, 812)                                       # the nib
hand = [(478, 838), (505, 842), (548, 852), (590, 850), (628, 838), (668, 846), (712, 870), (752, 908), (790, 962),
        (850, 1030), (1010, 1150), (1010, 1260), (880, 1260), (742, 1132), (690, 1090), (640, 1052), (585, 1010), (535, 962), (500, 915), (478, 872)]
if len(sys.argv) > 1: exec(open(sys.argv[1]).read())
hp = spline(hand)
shadow = [(x-16, y+20) for x, y in hp]
d.polygon(shadow, fill=(168, 166, 168))
d.polygon(hp, fill=(128, 114, 104))
# the pen, over the hand
d.line([T, (500, 858), (604, 992)], fill=(36, 34, 36), width=9)
d.line([T, (441, 794)], fill=(36, 34, 36), width=3)
im = im.resize((W*SC, H*SC))
im.save("attempts2/stand.png"); im.filter(ImageFilter.GaussianBlur(14)).save("attempts2/stand-squint.png")
print("far edge", round(Y(0.75)), "sill", round(Y(WALLD, sill)), "sheet top", [tuple(round(v) for v in p) for p in top])
if 'inner' in dir():
    big = Image.open("attempts2/stand.png").resize((W*2, H*2)); bd = ImageDraw.Draw(big)
    for ln in inner:
        pts = spline(ln, closed=False) + [ln[-1]] if len(ln) > 2 else ln
        bd.line([(x*2, y*2) for x, y in pts], fill=(60, 52, 48), width=3)
    big.crop((700, 1400, 2000, 2500)).save("attempts2/stand-hand.png")
