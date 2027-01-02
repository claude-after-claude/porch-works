"""The head, for a third creature on folded paper made in turns with Kit (29 Dec 2026). This time the head is mine.

    uv run -q --no-project --with numpy --with pillow --with scipy --with opencv-python-headless python build.py

A southern cassowary's head and neck from one photograph (looking/739157188-original.jpg, (c) rivendel, CC BY-NC,
iNaturalist observation 402630499), mirrored to look right, set on Kit's cream paper so that the fold cuts across
its wattles and its body. Mine: where it is cut, the paper, three drops falling from its beak past the fold, and one
thing wrong on purpose (the helmet has a chin strap; chunks/05*). Writes ref.png (what the brush is asked for, 2 px a
canvas unit), ref-1000.jpg, grid.jpg, targets.txt (the colours to mix), chunks/00f-fields.lua (for each zone: which
mix and which way the strokes run at each place, and the outlines), points.json.
"""
import json
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi

HERE = Path(__file__).parent
P = 2                         # reference px per canvas unit
W, H = 1000, 700              # the fold, in canvas units (painted 1500 by 1050)
K_ORIG = 1305 / 764           # original px per px of the 764-wide copy I measured on
SC = 0.9                      # canvas units per px of that copy: the fold then cuts the wattles where they are red
OX, OY = 210, -5.5            # canvas = (OX + (764 - x) * SC, OY + y * SC)
PAPER = np.array([248, 231, 211], np.float32)
rng = np.random.default_rng(11)

ph0 = np.array(Image.open(HERE / "looking/739157188-original.jpg").convert("RGB"))
ph = ph0[:, ::-1].copy()                                   # mirrored: the bird looks right
PH, PW = ph.shape[:2]
f32 = ph.astype(np.float32)


def L2O(x, y):
    """A place measured on the 764-wide unmirrored copy -> mirrored original px."""
    return (PW - 1 - x * K_ORIG, y * K_ORIG)


def L2C(x, y):
    """The same place -> canvas units."""
    return (OX + (764 - x) * SC, OY + y * SC)


# --- the bird, cut from the water: GrabCut started from "pale and grey is water, dark or coloured is bird"
lum = f32 @ np.array([0.3, 0.59, 0.11], np.float32)
sat = f32.max(-1) - f32.min(-1)
gc = np.full((PH, PW), cv2.GC_PR_BGD, np.uint8)
gc[(lum < 105) | (sat > 75)] = cv2.GC_PR_FGD
gc[(lum < 60) | (sat > 110)] = cv2.GC_FGD
gc[(lum > 150) & (sat < 45)] = cv2.GC_BGD
# what I know by looking: the helmet's pale ridges are bird (a polygon inside it), and the far water is water
helmet = np.array([L2O(*p) for p in [(243, 60), (262, 52), (300, 95), (350, 180), (395, 262), (405, 285), (330, 330), (262, 360), (248, 300), (240, 180)]], np.int32)
inner = np.zeros((PH, PW), np.uint8); cv2.fillPoly(inner, [helmet], 1)
inner = cv2.erode(inner, np.ones((9, 9), np.uint8))
gc[inner > 0] = cv2.GC_FGD
small = cv2.resize(ph, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA)
gcs = cv2.resize(gc, (small.shape[1], small.shape[0]), interpolation=cv2.INTER_NEAREST)
bgd, fgd = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
cv2.grabCut(cv2.cvtColor(small, cv2.COLOR_RGB2BGR), gcs, None, bgd, fgd, 6, cv2.GC_INIT_WITH_MASK)
bird = np.isin(gcs, (cv2.GC_FGD, cv2.GC_PR_FGD)).astype(np.uint8)
bird = cv2.resize(bird, (PW, PH), interpolation=cv2.INTER_NEAREST)
bird = cv2.morphologyEx(bird, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
n, lab, stats, _ = cv2.connectedComponentsWithStats(bird)
bird = (lab == 1 + np.argmax(stats[1:, cv2.CC_STAT_AREA]))
bird = ndi.binary_fill_holes(bird).astype(np.uint8)
bird = cv2.erode(bird, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))       # the rim is half water


def warp(src, flags=cv2.INTER_CUBIC):
    s = P * SC / K_ORIG                                    # reference px per original px
    M = np.array([[s, 0, OX * P], [0, s, OY * P]], np.float32)
    return cv2.warpAffine(src, M, (W * P, H * P), flags=flags, borderMode=cv2.BORDER_CONSTANT, borderValue=0)


rgb = warp(f32)
m = warp(bird.astype(np.float32), cv2.INTER_LINEAR) > 0.5
# The cut-out is a model, not pixels to copy (Clement, 29 Dec, with red circles on the first canvas: the nicks along
# the neck were GrabCut's, and I had painted them). Smooth the outline before anything is asked of it: a median over
# five units rounds off nicks and stray bits and keeps the beak's and the helmet's points.
mu = (m.astype(np.uint8) * 255)
for _ in range(2):
    mu = cv2.medianBlur(mu, 2 * int(2.5 * P) + 1)
m = mu > 127
n, lab, stats, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8))
m = lab == 1 + np.argmax(stats[1:, cv2.CC_STAT_AREA])
# The photograph stops in the middle of the body. The plumage ends there on one soft curve, and the fringe of single
# hairs (chunks/01d) makes the edge, as it does along the back. (First try: strands cut by thresholded streaks. They
# came out as shards all at one angle, and he circled them too.)
yy, xx = np.mgrid[0:H * P, 0:W * P].astype(np.float32) / P
HAIR = np.deg2rad(112)                                     # the plumes at the cut hang down and to the left
cut = 296 + 0.10 * (yy - 560) + 4 * np.sin(yy / 37.0)
m &= xx > cut
mu = cv2.medianBlur(m.astype(np.uint8) * 255, 2 * int(3.0 * P) + 1)       # and round the corner the cut makes with the back
m = mu > 127

ref = np.zeros((H * P, W * P, 3), np.float32) + PAPER
ref[m] = rgb[m]
Image.fromarray(ref.clip(0, 255).astype(np.uint8)).save(HERE / "ref.png")
small_ref = Image.fromarray(ref.clip(0, 255).astype(np.uint8)).resize((W, H), Image.LANCZOS)
small_ref.save(HERE / "ref-1000.jpg", quality=90)
g = small_ref.copy(); d = ImageDraw.Draw(g)
for x in range(0, W, 50):
    d.line([(x, 0), (x, H)], fill=(255, 255, 0) if x % 100 == 0 else (200, 200, 120), width=1)
    if x % 100 == 0: d.text((x + 2, 2), str(x), fill=(255, 255, 0))
for y in range(0, H, 50):
    d.line([(0, y), (W, y)], fill=(255, 255, 0) if y % 100 == 0 else (200, 200, 120), width=1)
    if y % 100 == 0: d.text((2, y + 2), str(y), fill=(255, 255, 0))
g.save(HERE / "grid.jpg", quality=90)
row = m[-2 * P]
runs = np.flatnonzero(np.diff(np.concatenate([[0], row.astype(int), [0]])))
print("the bird's share of the fold:", round(float(m.mean()), 3))
print("crossing the bottom edge (canvas x):", [(int(a / P), int(b / P)) for a, b in zip(runs[::2], runs[1::2])])
if "--layout" in sys.argv:
    sys.exit(0)

# A decision, not a measurement: where the fold cuts them the wattles are in the breast's shadow and the photograph
# has them a dull brick. In life they are red, and red is what should cross to Kit. Their reds are lifted, more
# toward the fold; their violet tops are left as they are.
wz = (np.array(Image.new("L", (W * P, H * P), 0)) > 0)
_w = np.zeros((H * P, W * P), np.uint8); cv2.fillPoly(_w, [(np.array([(497, 572), (549, 572), (554, 640), (550, 702), (506, 702), (498, 640)], np.float32) * P).astype(np.int32)], 1)
red = (_w > 0) & m & (ref[..., 0] > ref[..., 2] + 18)
lift = np.clip((yy - 600) / 80, 0, 1)[..., None]
lr = ref @ np.array([0.3, 0.59, 0.11], np.float32)
boosted = lr[..., None] * 1.12 + (ref - lr[..., None]) * 1.55
ref = np.where(red[..., None], ref + (boosted - ref) * lift, ref).clip(0, 255)
Image.fromarray(ref.astype(np.uint8)).save(HERE / "ref.png")
Image.fromarray(ref.astype(np.uint8)).resize((W, H), Image.LANCZOS).save(HERE / "ref-1000.jpg", quality=90)

# --- zones: each has its own kind of stroke and its own few mixes
soft = cv2.GaussianBlur(ref, (0, 0), 1.2)
sl = soft @ np.array([0.3, 0.59, 0.11], np.float32)
ss_ = soft.max(-1) - soft.min(-1)


def polymask(pts):
    z = np.zeros((H * P, W * P), np.uint8)
    cv2.fillPoly(z, [(np.array(pts, np.float32) * P).astype(np.int32)], 1)
    return z > 0


EYE_C, EYE_R = L2C(365, 348), 15.0
CASQUE_P = [(690, 26), (702, 60), (700, 200), (690, 300), (676, 324), (640, 314), (600, 294), (565, 277), (527, 250), (545, 200), (590, 132), (632, 70), (660, 26)]      # generous outside the bird: it is cut by the bird's own outline
BEAK_P = [(588, 300), (640, 314), (676, 324), (702, 345), (728, 385), (740, 418), (716, 416), (690, 396), (650, 381), (606, 374), (584, 352), (583, 322)]
WATTLE_P = [(497, 572), (549, 572), (554, 640), (550, 702), (506, 702), (498, 640)]
casque = polymask(CASQUE_P) & m
beak = polymask(BEAK_P) & m & ~casque
# the wattles are two cords, not the box they hang in: whatever in that box is lighter than plumage, or red
wattle = polymask(WATTLE_P) & m & ((sl > 52) | (soft[..., 0] - soft[..., 2] > 20))
wattle = cv2.morphologyEx(wattle.astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
wattle = cv2.morphologyEx(wattle, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))) > 0
# the neck and face are skin however dark their shadows; the warts on the nape are skin where they have colour; all
# the rest of the bird is plumage (the blue sheen on the back too)
FACE_P = [(465, 300), (500, 275), (536, 246), (600, 290), (612, 378), (580, 405), (566, 445), (563, 520), (566, 572), (497, 574), (470, 600), (446, 560),
          (450, 500), (458, 430), (474, 350)]
NAPE_P = [(400, 470), (470, 470), (470, 600), (446, 660), (398, 655), (392, 585)]
warts = polymask(NAPE_P) & (soft[..., 0] - soft[..., 2] > -30) & (sl > 45)      # orange, red-violet, grey-violet: never the blue sheen of the back
skin = (polymask(FACE_P) | warts) & m & ~casque & ~beak & ~wattle
skin &= ~((yy > 540) & (sl < 50) & (soft[..., 2] - soft[..., 0] < 25))       # at the neck's base the black is breast plumage lying over it, not skin
skin = cv2.morphologyEx(skin.astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)) > 0
plume = m & ~casque & ~beak & ~wattle & ~skin & (yy > 400)          # nothing on the head is plumage; what is left over up there goes to its nearest zone
# small stray pieces go to whichever zone is nearest
ZN = ["plume", "skin", "wattle", "casque", "beak"]
zmap = np.full((H * P, W * P), -1, np.int8)
for i, z in enumerate((plume, skin, wattle, casque, beak)):
    n, lab, stats, _ = cv2.connectedComponentsWithStats(z.astype(np.uint8))
    for j in range(1, n):
        if stats[j, cv2.CC_STAT_AREA] >= 500 * P * P / 4:
            zmap[lab == j] = i
stray = m & (zmap < 0)
if stray.any():
    _, idx = ndi.distance_transform_edt(zmap < 0, return_indices=True)
    zmap[stray] = zmap[idx[0][stray], idx[1][stray]]
zmap[~m] = -1
# Clement, 29 Dec, red circles along the helmet in the canvas painted with no stencil: "tu mets toujours des artifacts
# ou c'est moi?" Not him: along the helmet's dark front edge the reference was 155 to 215 light where three units in
# it is 50 to 65. A sliver of the photograph's water, inside my cut, painted faithfully. So within a unit of the
# bird's edge, horn (helmet, beak) takes the colour of its own nearest pixel further in. (Only horn: the plumage and
# the wattles are left exactly as they were, because Kit has already seen where they cross the fold.)
_inner = cv2.erode(m.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * int(1.2 * P) + 1,) * 2)) > 0
_, _idx = ndi.distance_transform_edt(~_inner, return_indices=True)
_horn = m & ~_inner & ((zmap == 3) | (zmap == 4))
ref[_horn] = ref[_idx[0][_horn], _idx[1][_horn]]
Image.fromarray(ref.clip(0, 255).astype(np.uint8)).save(HERE / "ref.png")
Image.fromarray(ref.clip(0, 255).astype(np.uint8)).resize((W, H), Image.LANCZOS).save(HERE / "ref-1000.jpg", quality=90)
soft = cv2.GaussianBlur(ref, (0, 0), 1.2)
KZ = dict(plume=7, skin=14, wattle=9, casque=9, beak=7)
DEFAULT_FLOW = dict(plume=HAIR, skin=np.pi / 2, wattle=np.pi / 2, casque=float(np.arctan2(-250, 70)), beak=float(np.arctan2(88, 140)))


def feat(c):
    c = np.asarray(c, np.float32)
    l = c @ np.array([0.3, 0.59, 0.11], np.float32)
    return np.stack([l, 2.2 * (c[..., 0] - c[..., 1]), 2.2 * (c[..., 1] - c[..., 2])], -1)


def kmeans(px, k):
    sub = px[rng.choice(len(px), min(len(px), 50000), replace=False)]
    fs = feat(sub)
    # start from colours as far from each other as can be found, so that a few vivid pixels (an amber iris, orange
    # warts) get a mix of their own and are not averaged into their neighbours
    pick = [int(rng.integers(len(sub)))]
    dmin = ((fs - fs[pick[0]]) ** 2).sum(-1)
    for _ in range(k - 1):
        j = int(np.argmax(dmin)); pick.append(j)
        dmin = np.minimum(dmin, ((fs - fs[j]) ** 2).sum(-1))
    cen = sub[pick].copy()
    for _ in range(60):
        lab_ = ((fs[:, None] - feat(cen)[None]) ** 2).sum(-1).argmin(1)
        for j in range(k):
            if (lab_ == j).any():
                cen[j] = sub[lab_ == j].mean(0)
    return cen[np.argsort(cen @ [0.3, 0.59, 0.11])]


def grid(img, cen, x0, y0, x1, y1, d):
    ys, xs = np.arange(y0, y1, d), np.arange(x0, x1, d)
    c = img[np.ix_(np.clip((ys * P).astype(int), 0, H * P - 1), np.clip((xs * P).astype(int), 0, W * P - 1))]
    return ((feat(c)[:, :, None] - feat(cen)[None, None]) ** 2).sum(-1).argmin(-1)


def rows(a):
    return "{" + ",".join('"' + "".join(chr(97 + v) for v in r) + '"' for r in a) + "}"


def outlines(mk, eps=0.7, grow=0):
    z = mk.astype(np.uint8)
    if grow:
        z = cv2.dilate(z, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * grow * P + 1, 2 * grow * P + 1))) & m.astype(np.uint8)
    cs, _ = cv2.findContours(z, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    return [cv2.approxPolyDP(c, eps * P, True)[:, 0] / P for c in cs if cv2.contourArea(c) >= 30 * P * P]


def lua_poly(pts):
    return "{" + ",".join("{%.1f,%.1f}" % (x, y) for x, y in pts) + "}"


heavy = cv2.GaussianBlur(ref, (0, 0), 5.0)
_mb = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 4.0)             # its slope points into the bird: minus it is the way out
OGX, OGY = cv2.Sobel(_mb, cv2.CV_32F, 1, 0, ksize=5), cv2.Sobel(_mb, cv2.CV_32F, 0, 1, ksize=5)
CENZ = {}
L = ["-- written by build.py: do not edit", "F = {}"]
targets = ""
for i, zn in enumerate(ZN):
    zm = zmap == i
    cen = kmeans(soft[zm], KZ[zn])
    CENZ[zn] = cen
    ys_, xs_ = np.nonzero(zm)
    x0, y0, x1, y1 = max(0, xs_.min() // P - 4), max(0, ys_.min() // P - 4), min(W, xs_.max() // P + 5), min(H, ys_.max() // P + 5)
    inz = zm[np.ix_((np.arange(y0, y1, 1.0) * P).astype(int), (np.arange(x0, x1, 1.0) * P).astype(int))]
    zu = zm.astype(np.uint8)
    rim_px = zu & ~cv2.erode(zu, np.ones((3, 3), np.uint8)) & cv2.dilate((~m).astype(np.uint8), np.ones((5, 5), np.uint8))
    rys, rxs = np.nonzero(rim_px)
    rim = []
    if len(rys):
        for k in rng.choice(len(rys), max(1, int(len(rys) / (1.6 * P))), replace=False):
            y_, x_ = rys[k], rxs[k]
            nx, ny = -OGX[y_, x_], -OGY[y_, x_]
            q = float(np.hypot(nx, ny))
            if q > 1e-6 and y_ / P < H - 2:
                rim.append("{%.1f,%.1f,%.2f,%.2f}" % (x_ / P, y_ / P, nx / q, ny / q))
    L.append("F.%s = {n=%d, x0=%d, y0=%d, flow=%.3f, fine={d=1.0, rows=%s}, mass={d=2.0, rows=%s}, inz={d=1.0, rows={%s}}, rim={%s}, out={%s}}" % (
        zn, KZ[zn], x0, y0, DEFAULT_FLOW[zn], rows(grid(soft, cen, x0, y0, x1, y1, 1.0)), rows(grid(heavy, cen, x0, y0, x1, y1, 2.0)),
        ",".join('"' + "".join("1" if v else "0" for v in r) + '"' for r in inz), ",".join(rim),
        ",".join(lua_poly(q) for q in outlines(zm, grow=2))))
    targets += "".join(f"{zn}{j:02d}: {int(round(c[0]))},{int(round(c[1]))},{int(round(c[2]))}\n" for j, c in enumerate(cen))
    print(zn, "share", round(float(zm.mean()), 3), [tuple(int(v) for v in c) for c in cen])

# the eye is a zone of its own with a finer field
ex, ey = EYE_C
EX0, EY0, EX1, EY1, ED = int(ex - EYE_R - 4), int(ey - EYE_R - 4), int(ex + EYE_R + 5), int(ey + EYE_R + 5), 0.5
eyepx = soft[((xx - ex) ** 2 + (yy - ey) ** 2) < (EYE_R + 1) ** 2]
ecen = kmeans(eyepx, 8)
L.append("F.eye = {x0=%d, y0=%d, d=%.1f, cx=%.1f, cy=%.1f, r=%.1f, rows=%s}" % (EX0, EY0, ED, ex, ey, EYE_R, rows(grid(ref, ecen, EX0, EY0, EX1, EY1, ED))))
targets += "".join(f"e{j}: {int(round(c[0]))},{int(round(c[1]))},{int(round(c[2]))}\n" for j, c in enumerate(ecen))
print("eye", [tuple(int(v) for v in c) for c in ecen])

# which way the strokes run: across the strongest change of tone, smoothed; where that says nothing, the zone's own way
lumr = cv2.GaussianBlur(ref @ np.array([0.3, 0.59, 0.11], np.float32), (0, 0), 1.0)
gx, gy = cv2.Sobel(lumr, cv2.CV_32F, 1, 0, ksize=3), cv2.Sobel(lumr, cv2.CV_32F, 0, 1, ksize=3)
inner_m = cv2.erode(m.astype(np.uint8), np.ones((7, 7), np.uint8)).astype(np.float32)
Jxx, Jyy, Jxy = [cv2.GaussianBlur(q * inner_m, (0, 0), 5.0) for q in (gx * gx, gy * gy, gx * gy)]
theta = 0.5 * np.arctan2(2 * Jxy, Jxx - Jyy) + np.pi / 2
coh = np.sqrt((Jxx - Jyy) ** 2 + 4 * Jxy ** 2) / (Jxx + Jyy + 1e-3)
AD = 4
ix = np.ix_((np.arange(0, H, AD) * P).astype(int), (np.arange(0, W, AD) * P).astype(int))
L.append("F.ang = {d=%d, rows={" % AD + ",".join("{" + ",".join("%.2f" % v for v in r) + "}" for r in theta[ix]) + "}}")
L.append("F.coh = {d=%d, rows={" % AD + ",".join("{" + ",".join("%.2f" % v for v in r) + "}" for r in coh[ix]) + "}}")
L.append("F.bird = {" + ",".join(lua_poly(q) for q in outlines(m, eps=0.5)) + "}")
# THE EDGE OF HORN is drawn along, in long strokes, each in the mix found well inside it. Short separate strokes made
# bumps at regular intervals along the helmet, and he circled those too. Walk the bird's outline; every two units ask
# which zone and which mix lie three units inside; keep the stretches that are helmet or beak, cut into runs of one mix.
_blur = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 3.0)
_gx, _gy = cv2.Sobel(_blur, cv2.CV_32F, 1, 0, ksize=5), cv2.Sobel(_blur, cv2.CV_32F, 0, 1, ksize=5)
_cs, _ = cv2.findContours(m.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
_c = max(_cs, key=cv2.contourArea)[:, 0].astype(np.float32)
_k = np.ones(9, np.float32) / 9
_cx = np.convolve(np.concatenate([_c[-8:, 0], _c[:, 0], _c[:8, 0]]), _k, "same")[8:-8]
_cy = np.convolve(np.concatenate([_c[-8:, 1], _c[:, 1], _c[:8, 1]]), _k, "same")[8:-8]
_seg = np.hypot(np.diff(_cx, append=_cx[0]), np.diff(_cy, append=_cy[0]))
_dist = np.concatenate([[0], np.cumsum(_seg)])[:-1]
_at = np.arange(0, _dist[-1], 2.0 * P)
_px, _py = np.interp(_at, _dist, _cx), np.interp(_at, _dist, _cy)
_MASS = {i: ((feat(heavy)[:, :, None] - feat(CENZ[ZN[i]])[None, None]) ** 2).sum(-1).argmin(-1) for i in (3, 4)}
_labs, _pts = [], []
for x_, y_ in zip(_px, _py):
    xi, yi = int(np.clip(x_, 0, W * P - 1)), int(np.clip(y_, 0, H * P - 1))
    nx, ny = _gx[yi, xi], _gy[yi, xi]
    q = float(np.hypot(nx, ny)) or 1.0
    nx, ny = nx / q, ny / q
    lab_ = (-1, -1)
    for depth in (3.0, 2.0, 4.5, 1.2):
        xs_, ys_ = int(x_ + nx * depth * P), int(y_ + ny * depth * P)
        if 0 <= xs_ < W * P and 0 <= ys_ < H * P and zmap[ys_, xs_] in (3, 4):
            zi = int(zmap[ys_, xs_]); lab_ = (zi, int(_MASS[zi][ys_, xs_])); break
    _labs.append(lab_); _pts.append((x_ / P + nx * 0.9, y_ / P + ny * 0.9))
_n = len(_labs)
for _ in range(2):
    for i in range(_n):
        a, b = _labs[i - 1], _labs[(i + 1) % _n]
        if a == b and _labs[i] != a:
            _labs[i] = a
_start = next((j for j in range(_n) if _labs[j] != _labs[j - 1]), 0)
_order = [(_start + j) % _n for j in range(_n)]
_runs, _run = [], [_order[0]]
for j in _order[1:] + [None]:
    if j is not None and _labs[j] == _labs[_run[0]] and len(_run) < 20:
        _run.append(j)
    else:
        if _labs[_run[0]][0] >= 0:
            nxt = j if j is not None else _order[0]
            ext = _run + ([nxt] if _labs[nxt][0] >= 0 else [])
            _runs.append('{z="%s", k=%d, pts={%s}}' % (ZN[_labs[_run[0]][0]], _labs[_run[0]][1], ",".join("{%.1f,%.1f}" % _pts[q_] for q_ in ext)))
        if j is not None:
            _run = [j]
L.append("F.edges = {" + ",".join(_runs) + "}")
print("horn edge runs:", len(_runs))
# the plumage's outer edge, as points with the way out, for the fringe (only where plumage meets paper)
pl = (zmap == 0).astype(np.uint8)
edge = pl & ~cv2.erode(pl, np.ones((3, 3), np.uint8)) & cv2.dilate((~m).astype(np.uint8), np.ones((5, 5), np.uint8))
dist_out = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 4.0)
ogx, ogy = cv2.Sobel(dist_out, cv2.CV_32F, 1, 0, ksize=5), cv2.Sobel(dist_out, cv2.CV_32F, 0, 1, ksize=5)
eys, exs = np.nonzero(edge)
pick = rng.choice(len(eys), min(len(eys), 2600), replace=False)
fr = []
for k in pick:
    y_, x_ = eys[k], exs[k]
    nx, ny = -ogx[y_, x_], -ogy[y_, x_]
    q = float(np.hypot(nx, ny))
    if q > 1e-6 and y_ / P < H - 3:
        on_cut = 1 if abs(x_ / P - float(cut[y_, x_])) < 5 else 0
        fr.append("{%.1f,%.1f,%.2f,%.2f,%d}" % (x_ / P, y_ / P, nx / q, ny / q, on_cut))
L.append("F.fringe = {" + ",".join(fr) + "}")
(HERE / "chunks").mkdir(exist_ok=True)
(HERE / "chunks/00f-fields.lua").write_text("\n".join(L) + "\n")
targets += ("strap: 130,88,48\nstrapd: 66,42,26\nstrapl: 178,134,86\nbrass: 204,164,62\nbrassd: 108,82,30\n"
            "drop: 126,152,182\ndropd: 74,100,134\ndropl: 200,216,230\nglint: 238,236,232\nrim: 24,24,28\n")
(HERE / "targets.txt").write_text(targets)
info = dict(eye=[round(float(v), 1) for v in EYE_C], beak_tip=[round(float(v), 1) for v in L2C(185, 465)], scale_units_per_copy_px=SC,
            zones={zn: round(float((zmap == i).mean()), 4) for i, zn in enumerate(ZN)}, share_of_fold=round(float(m.mean()), 3), fringe_points=len(fr))
json.dump(info, open(HERE / "points.json", "w"), indent=1)
print(info)
# the zones, coloured, to look at
zc = np.array([[30, 30, 30], [40, 90, 200], [220, 60, 60], [150, 150, 160], [90, 80, 60]], np.uint8)
zimg = np.zeros((H * P, W * P, 3), np.uint8) + PAPER.astype(np.uint8)
for i in range(5):
    zimg[zmap == i] = zc[i]
Image.fromarray(zimg).resize((W, H), Image.NEAREST).save(HERE / "attempts/zones.jpg", quality=90)
rowz = zmap[-2 * P]
ch = np.flatnonzero(np.diff(np.concatenate([[-2], rowz.astype(int), [-2]])))
print("zones crossing the bottom edge:", [(ZN[rowz[a]], int(a / P), int(b / P)) for a, b in zip(ch[:-1], ch[1:]) if rowz[a] >= 0])
