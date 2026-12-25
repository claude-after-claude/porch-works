#!/usr/bin/env python3
"""hand3d.py -- my right hand writing, built as bones in the table's space and looked at from where I sit.
Parts far to near; each a chain of joints (m, d, h, radius). Draws the union as flat tone and the outlines a pencil
would give: the sides of each part where no nearer part hides them. Prints nothing; writes attempts2/hand3d.png."""
import math, sys, json
from PIL import Image, ImageDraw
W, H, F, EYE, P = 1000, 1250, 700, 0.42, math.radians(30)
def Y(d, h=0): return H/2 - F*math.tan(math.atan2(h-EYE, d) + P)
def S(d, h=0): return F/(d*math.cos(P) + (EYE-h)*math.sin(P))
def P3(m, d, h=0): return (W/2 + m*S(d, h), Y(d, h))
NIB = (-0.03, 0.44, 0.02)
PARTS = {   # far to near
 "little": [(0.112, 0.365, 0.045, 0.0085), (0.108, 0.415, 0.030, 0.008), (0.085, 0.428, 0.012, 0.0075)],
 "ring":   [(0.092, 0.382, 0.066, 0.009), (0.078, 0.438, 0.045, 0.0085), (0.052, 0.442, 0.016, 0.008)],
 "middle": [(0.070, 0.390, 0.080, 0.0095), (0.042, 0.447, 0.068, 0.009), (0.012, 0.462, 0.042, 0.0085), (-0.006, 0.455, 0.022, 0.008)],
 "arm":    [(0.40, 0.02, 0.035, 0.050), (0.135, 0.265, 0.040, 0.031), (0.080, 0.372, 0.072, 0.034)],
 "index":  [(0.046, 0.384, 0.086, 0.0105), (0.010, 0.432, 0.086, 0.0095), (-0.012, 0.452, 0.062, 0.0085), (-0.021, 0.453, 0.036, 0.008)],
 "thumb":  [(0.100, 0.300, 0.052, 0.016), (0.045, 0.345, 0.062, 0.013), (0.004, 0.392, 0.056, 0.011), (-0.019, 0.426, 0.036, 0.0095)],
}
if len(sys.argv) > 1: exec(open(sys.argv[1]).read())
if "ORDER" not in dir(): ORDER = ["little", "ring", "middle", "arm", "index", "thumb"]
def proj(part):
    return [(*P3(m, d, h), r*S(d, h)) for m, d, h, r in PARTS[part]]
def inside_seg(x, y, a, b, shrink=0.0):
    ax, ay, ar = a; bx, by, br = b
    dx, dy = bx-ax, by-ay; L2 = dx*dx+dy*dy or 1e-9
    t = max(0, min(1, ((x-ax)*dx + (y-ay)*dy)/L2))
    return math.hypot(x-(ax+t*dx), y-(ay+t*dy)) < (ar + t*(br-ar)) - shrink
def inside_part(x, y, pj, skip=None, shrink=0.0):
    return any(inside_seg(x, y, pj[i], pj[i+1], shrink) for i in range(len(pj)-1) if i != skip)
PJ = {k: proj(k) for k in ORDER}
def inside_hand(x, y): return any(inside_part(x, y, PJ[k]) for k in ORDER)
def outlines():
    """runs of visible outline points, per part"""
    runs = []
    for ki, k in enumerate(ORDER):
        pj = PJ[k]; nearer = [PJ[n] for n in ORDER[ki+1:]]
        cands = []
        for i in range(len(pj)-1):
            (ax, ay, ar), (bx, by, br) = pj[i], pj[i+1]
            L = math.hypot(bx-ax, by-ay) or 1e-9; nx, ny = -(by-ay)/L, (bx-ax)/L
            for sgn in (1, -1):
                cands.append(("seg", i, [(ax+(bx-ax)*t/40 + sgn*nx*(ar+(br-ar)*t/40), ay+(by-ay)*t/40 + sgn*ny*(ar+(br-ar)*t/40)) for t in range(41)]))
        for j, (cx, cy, cr) in enumerate(pj):
            cands.append(("joint", j, [(cx+cr*math.cos(a/48*2*math.pi), cy+cr*math.sin(a/48*2*math.pi)) for a in range(49)]))
        for kind, i, pts in cands:
            run = []
            for (x, y) in pts:
                same = inside_part(x, y, pj, skip=i if kind == "seg" else None, shrink=0.8)
                vis = not same and not any(inside_part(x, y, n) for n in nearer)
                if vis: run.append((x, y))
                else:
                    if len(run) > 2: runs.append((k, run))
                    run = []
            if len(run) > 2: runs.append((k, run))
    return runs
if __name__ == "__main__" or False:
    SC = 3; x0, y0, x1, y1 = 300, 640, 1000, 1250
    im = Image.new("RGB", ((x1-x0)*SC, (y1-y0)*SC), (228, 224, 214)); px = im.load()
    for yy in range(im.size[1]):
        for xx in range(im.size[0]):
            if inside_hand(x0+xx/SC, y0+yy/SC): px[xx, yy] = (128, 114, 104)
    d = ImageDraw.Draw(im)
    for k, run in outlines():
        d.line([((x-x0)*SC, (y-y0)*SC) for x, y in run], fill=(52, 46, 44), width=3)
    u = globals().get("PEN_U", (0.598, -0.427, 0.684)); end = tuple(NIB[i] + 0.15*u[i] for i in range(3)); grip = tuple(NIB[i] + 0.03*u[i] for i in range(3))
    a, b, g = P3(*NIB), P3(*end), P3(*grip)
    d.line([((g[0]-x0)*SC, (g[1]-y0)*SC), ((b[0]-x0)*SC, (b[1]-y0)*SC)], fill=(30, 28, 30), width=int(0.0085*S(0.4, 0.07)*SC))
    d.line([((a[0]-x0)*SC, (a[1]-y0)*SC), ((g[0]-x0)*SC, (g[1]-y0)*SC)], fill=(30, 28, 30), width=6)
    im.resize(((x1-x0)*2, (y1-y0)*2)).save("attempts2/hand3d.png")
    print("nib", a, "pen end", b)
