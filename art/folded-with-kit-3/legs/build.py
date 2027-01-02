"""The legs, for the third creature on folded paper made in turns with Kit (29 Dec 2026): my head, Kit's middle, my legs.

    uv run -q --no-project --with numpy --with pillow --with scipy --with opencv-python-headless python build.py [--layout]

Kit's sixty rows (../kit/strip-0.png) let three things through: two smooth black bands, mirror images of each other,
and a shaggy black band that leans left. I take each at its word: the bands are two thin legs, and they go down into
a pair of roller skates (looking/legs/skate-A…, Fred Hsu, CC BY-SA 4.0, mirrored to roll right); the shaggy band ends
in a tuft, and a cat (looking/legs/cat-B…, Meekahoo, CC BY-SA 3.0, mirrored) sits in the way and reaches up for it.
My fault on purpose: the two skates' laces are tied to each other (chunks, by hand).

Writes ref.png (what the brush is asked for, 2 px a canvas unit), ref-1000.jpg, grid.jpg, targets.txt (colours to
mix), chunks/00f-fields.lua (for each zone: which mix and which way the strokes run at each place; outlines),
points.json (where things are, for the steps drawn by hand).
"""
import json
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi

HERE = Path(__file__).parent
LOOK = HERE.parent / "looking/legs"
P = 2                         # reference px per canvas unit
W, H = 1000, 700              # the fold, in canvas units (painted 1500 by 1050)
PAPER = np.array([248, 231, 211], np.float32)
LUM = np.array([0.3, 0.59, 0.11], np.float32)
rng = np.random.default_rng(12)
GROUND = 652.0                # where wheels and paws stand, canvas y

# --- Kit's edge, measured on the strip (px of 1500) -> canvas units
K = 1000 / 1500
LEG_L = (318 * K, 356 * K)    # 212.0 .. 237.3
LEG_R = (656 * K, 693 * K)    # 437.3 .. 462.0
TAIL = (968 * K, 1030 * K)    # 645.3 .. 686.7

# --- the skates: one photograph of a pair, already cut out (alpha), mirrored so that they roll right
sk = np.array(Image.open(LOOK / "skate-A-profile-pair-FredHsu.png").convert("RGBA"))[:, ::-1].copy()
sk_rgb, sk_a = sk[..., :3].astype(np.float32), (sk[..., 3] > 128).astype(np.uint8)
sk_a = cv2.morphologyEx(sk_a, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8))
n, lab, stats, _ = cv2.connectedComponentsWithStats(sk_a)
big = sorted(range(1, n), key=lambda j: -stats[j, cv2.CC_STAT_AREA])[:2]
big.sort(key=lambda j: stats[j, cv2.CC_STAT_LEFT])          # the left one in the mirrored view first
SK = []
for j in big:
    x, y, w, h = (int(stats[j, c]) for c in (cv2.CC_STAT_LEFT, cv2.CC_STAT_TOP, cv2.CC_STAT_WIDTH, cv2.CC_STAT_HEIGHT))
    SK.append(dict(rgb=sk_rgb[y:y + h, x:x + w], m=(lab[y:y + h, x:x + w] == j).astype(np.float32), w=w, h=h))
    print("skate", (x, y, w, h))

# --- the cat, cut from its grey studio ground: GrabCut started from "warm or dark is cat, flat grey is ground"
ct = np.array(Image.open(LOOK / "cat-B-siamese-sitting.jpg").convert("RGB"))[:, ::-1].copy()
cf = ct.astype(np.float32)
cl = cf @ LUM
warm = cf[..., 0] - cf[..., 2]
gc = np.full(ct.shape[:2], cv2.GC_PR_BGD, np.uint8)
gc[(warm > 22) | (cl < 75)] = cv2.GC_PR_FGD
gc[(warm > 38) | (cl < 45)] = cv2.GC_FGD
gc[(np.abs(warm) < 8) & (cl > 95) & (cl < 200)] = cv2.GC_BGD
gc[:8] = cv2.GC_BGD; gc[:, :8] = cv2.GC_BGD; gc[:, -8:] = cv2.GC_BGD
gc[560:, :] = np.where(gc[560:, :] == cv2.GC_FGD, cv2.GC_PR_FGD, gc[560:, :])
# what I know by looking: its near hind leg is white fur (cut away as "ground" at first), and inside the curl of its
# tail the floor shows
_hind = np.zeros(ct.shape[:2], np.uint8); cv2.fillPoly(_hind, [np.array([(248, 428), (300, 412), (326, 470), (322, 546), (300, 549), (262, 546), (249, 500)], np.int32)], 1)
gc[_hind > 0] = cv2.GC_FGD
_curl = np.zeros(ct.shape[:2], np.uint8); cv2.ellipse(_curl, (243, 520), (18, 10), 0, 0, 360, 1, -1)
gc[_curl > 0] = cv2.GC_BGD
bgd, fgd = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
cv2.grabCut(cv2.cvtColor(ct, cv2.COLOR_RGB2BGR), gc, None, bgd, fgd, 8, cv2.GC_INIT_WITH_MASK)
cm = np.isin(gc, (cv2.GC_FGD, cv2.GC_PR_FGD)).astype(np.uint8)
cm = cv2.morphologyEx(cm, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
n, lab, stats, _ = cv2.connectedComponentsWithStats(cm)
cm = (lab == 1 + np.argmax(stats[1:, cv2.CC_STAT_AREA]))
cm = ndi.binary_fill_holes(cm) & ~(_curl > 0)
ys, xs = np.nonzero(cm)
CAT = dict(x0=int(xs.min()), y0=int(ys.min()), x1=int(xs.max()), y1=int(ys.max()))
print("cat box in its photograph (mirrored):", CAT)


def place(rgb, mask, s, ox, oy, rot=0.0, pivot=(0, 0)):
    """A cut-out -> the reference frame: canvas = (ox, oy) + s * R(rot) * (src - pivot) + s * pivot."""
    c, sn = np.cos(rot), np.sin(rot)
    px, py = pivot
    a = P * s
    M = np.array([[a * c, -a * sn, P * ox + a * (px - c * px + sn * py)],
                  [a * sn, a * c, P * oy + a * (py - sn * px - c * py)]], np.float32)
    flags = cv2.INTER_AREA if a < 1 else cv2.INTER_CUBIC
    out = cv2.warpAffine(rgb, M, (W * P, H * P), flags=flags, borderMode=cv2.BORDER_REPLICATE)
    mk = cv2.warpAffine(mask.astype(np.float32), M, (W * P, H * P), flags=cv2.INTER_LINEAR, borderValue=0) > 0.5
    return out, mk, M


def from_inside(rgb, mk, units):
    """Clement, 29 Dec, red circles along the helmet's edge in the head painted with no stencil: "tu mets toujours des
    artifacts ou c'est moi?" Not him. A cut-out's outermost pixels are half ground (pale water along a dark helmet,
    grey studio along a cream cat), and smoothing the outline takes in more of it; the brush then copies that sliver.
    So within `units` of its edge, and wherever the smoothed outline goes beyond it, a thing takes the colour of its
    own nearest pixel further in."""
    inner = cv2.erode(mk.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * int(units * P) + 1,) * 2)) > 0
    _, idx = ndi.distance_transform_edt(~inner, return_indices=True)
    return rgb[idx[0], idx[1]]


def smooth(mk, units):
    """A cut-out is a model, not pixels to copy: a median over that many units rounds off nicks and stray bits."""
    mu = mk.astype(np.uint8) * 255
    for _ in range(2):
        mu = cv2.medianBlur(mu, 2 * int(units * P) + 1)
    mk = mu > 127
    n, lab, stats, _ = cv2.connectedComponentsWithStats(mk.astype(np.uint8))
    return lab == 1 + np.argmax(stats[1:, cv2.CC_STAT_AREA])


# --- where everything stands (canvas units). A skate is SK_L long; its leg comes down into the middle of its collar.
SK_L = 215.0
ref = np.zeros((H * P, W * P, 3), np.float32) + PAPER
THING = {}                                       # name -> mask in the reference frame
PL = {}
for name, S, leg in (("rear", SK[0], LEG_L), ("front", SK[1], LEG_R)):
    s = SK_L / S["w"]
    col = np.flatnonzero(S["m"][int(0.03 * S["h"]):int(0.10 * S["h"])].any(0))      # the collar's opening: the top few rows of the boot
    ccx = (col.min() + col.max()) / 2
    ox = (leg[0] + leg[1]) / 2 - ccx * s
    oy = GROUND - S["h"] * s
    rgb, mk, M = place(S["rgb"], S["m"], s, ox, oy)
    rgb = from_inside(rgb, mk, 1.0)
    mk = smooth(mk, 1.2)
    ref[mk] = rgb[mk]
    THING[name] = mk
    PL[name] = dict(s=s, ox=ox, oy=oy, collar=[ox + col.min() * s, ox + col.max() * s], top=oy, x1=ox + S["w"] * s)
    print(name, "skate: x %.0f..%.0f, top %.0f, collar %.0f..%.0f" % (ox, ox + S["w"] * s, oy, ox + col.min() * s, ox + col.max() * s))

CAT_H = 312.0                                    # from the raised paw's top to the ground
cs = CAT_H / (CAT["y1"] - CAT["y0"])
cat_left = PL["front"]["x1"] + 14                # its standing forepaw clear of the front skate's toe
cox = cat_left - CAT["x0"] * cs
coy = GROUND - CAT["y1"] * cs
crgb, cmk, _ = place(cf, cm, cs, cox, coy)
crgb = from_inside(crgb, cmk, 1.3)
cmk = smooth(cmk, 0.8)
ref[cmk] = crgb[cmk]
THING["cat"] = cmk
ys, xs = np.nonzero(cmk)
paw_row = ys.min() + 6
paw_x = xs[ys < ys.min() + 8]
PL["cat"] = dict(s=cs, ox=cox, oy=coy, x0=xs.min() / P, x1=xs.max() / P, y0=ys.min() / P, paw=[float(paw_x.mean()) / P, ys.min() / P])
print("cat: x %.0f..%.0f, y %.0f..%.0f, raised paw's top at (%.0f, %.0f)" % (xs.min() / P, xs.max() / P, ys.min() / P, ys.max() / P, paw_x.mean() / P, ys.min() / P))
PL["legs"] = dict(left=LEG_L, right=LEG_R, tail=TAIL, ground=GROUND)

# --- the mock: the things in place, with what will be drawn by hand roughed in as flat lines (only in the mock)
mock = Image.fromarray(ref.clip(0, 255).astype(np.uint8))
d = ImageDraw.Draw(mock)
INK = (28, 33, 41)
for leg, nm in ((LEG_L, "rear"), (LEG_R, "front")):
    d.rectangle([leg[0] * P, 0, leg[1] * P, (PL[nm]["top"] + 14) * P], fill=INK)
tx = [(TAIL[0] + TAIL[1]) / 2, (TAIL[0] + TAIL[1]) / 2 - 16, PL["cat"]["paw"][0] + 4]
ty = [0, 120, PL["cat"]["paw"][1] - 6]
d.line([(tx[0] * P, ty[0] * P), (tx[1] * P, ty[1] * P), (tx[2] * P, ty[2] * P)], fill=INK, width=int(36 * P))
mock2 = np.array(mock)
for nm in ("rear", "front", "cat"):
    mock2[THING[nm]] = ref[THING[nm]].clip(0, 255).astype(np.uint8)
mock = Image.fromarray(mock2)
small = mock.resize((W, H), Image.LANCZOS)
small.save(HERE / "ref-mock.jpg", quality=90)
g = small.copy(); d = ImageDraw.Draw(g)
for x in range(0, W, 50):
    d.line([(x, 0), (x, H)], fill=(255, 120, 0) if x % 100 == 0 else (230, 190, 120), width=1)
    if x % 100 == 0: d.text((x + 2, 2), str(x), fill=(200, 60, 0))
for y in range(0, H, 50):
    d.line([(0, y), (W, y)], fill=(255, 120, 0) if y % 100 == 0 else (230, 190, 120), width=1)
    if y % 100 == 0: d.text((2, y + 2), str(y), fill=(200, 60, 0))
g.save(HERE / "grid.jpg", quality=90)
json.dump(PL, open(HERE / "points.json", "w"), indent=1, default=float)
if "--layout" in sys.argv:
    sys.exit(0)

# ---------------------------------------------------------------------------------------------------------------
yy, xx = np.mgrid[0:H * P, 0:W * P].astype(np.float32) / P


def polymask(pts):
    z = np.zeros((H * P, W * P), np.uint8)
    cv2.fillPoly(z, [(np.array(pts, np.float32) * P).astype(np.int32)], 1)
    return z > 0


# A decision, not a measurement: the photograph's laces are white with blue flecks, and a white lace on cream paper
# cannot be seen leaving its boot. Both skates are laced in red (the stripe's red, and the wattles').
LACING = dict(
    rear=[(241, 458), (252, 451), (264, 463), (288, 484), (288, 497), (278, 502), (284, 516), (298, 530), (320, 540), (342, 546), (340, 559), (312, 554),
          (292, 546), (272, 531), (258, 513), (250, 491), (244, 472)],
    front=[(464, 460), (474, 454), (487, 468), (503, 492), (506, 508), (500, 512), (510, 528), (530, 540), (556, 548), (574, 553), (572, 564), (545, 559),
           (520, 552), (500, 541), (487, 523), (477, 500), (469, 480)])
RED = np.array([200, 46, 42], np.float32)
lum0 = ref @ LUM
for nm in ("rear", "front"):
    z = polymask(LACING[nm]) & THING[nm] & (lum0 > 92) & ((ref[..., 2] - ref[..., 0]) < 72)
    # the white stripe's tip lies under the laces and is not a lace: whatever is white and broader than a lace stays white
    white = ((lum0 > 140) & ((ref.max(-1) - ref.min(-1)) < 70) & THING[nm]).astype(np.uint8)
    broad = cv2.morphologyEx(white, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15)))
    # ... and so does its narrow tip, which runs up to the eyelets: white joined to the broad white, within 14 units of it
    near = cv2.dilate(broad, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (57, 57)))
    n_, lab_, _, _ = cv2.connectedComponentsWithStats(white & near)
    keep = np.unique(lab_[broad > 0]); keep = keep[keep > 0]
    stripe = np.isin(lab_, keep).astype(np.uint8)
    z &= ~(cv2.dilate(stripe, np.ones((3, 3), np.uint8)) > 0)
    z = cv2.morphologyEx(z.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8)) > 0
    k = np.clip(lum0 / 205.0, 0.5, 1.08)[..., None]
    ref = np.where(z[..., None], RED * k, ref)
    PL[nm]["lace_px"] = int(z.sum())
# Left out on purpose: the maker's seal stamped on the rear boot's ankle. At this size it is a pale smudge, and a
# picture I remake is mine to edit (Clement, 29 Dec: "don't forget that you're also taking ownership of it").
_d = ((xx - 226) ** 2 + (yy - 495) ** 2) < 16 ** 2
_l = ref @ LUM
_seal = _d & THING["rear"] & (_l > np.median(_l[_d & THING["rear"]]) + 9)
_seal = cv2.dilate(_seal.astype(np.uint8), np.ones((5, 5), np.uint8))
ref = cv2.inpaint(ref.clip(0, 255).astype(np.uint8), _seal, 6, cv2.INPAINT_TELEA).astype(np.float32)
Image.fromarray(ref.clip(0, 255).astype(np.uint8)).save(HERE / "ref.png")
Image.fromarray(ref.clip(0, 255).astype(np.uint8)).resize((W, H), Image.LANCZOS).save(HERE / "ref-1000.jpg", quality=92)

# --- zones. A skate is two: its boot (leather, laces) and its gear (sole, plate, trucks, wheels). The cat is one.
soft = cv2.GaussianBlur(ref, (0, 0), 1.2)
sl = soft @ LUM
ssat = soft.max(-1) - soft.min(-1)
ZONES = {}
for nm, tag in (("rear", "A"), ("front", "B")):
    mk = THING[nm]
    ys, xs = np.nonzero(mk)
    top, bot = ys.min(), ys.max()
    y_from = int(top + 0.60 * (bot - top))
    sole = np.full(W * P, np.nan, np.float32)
    for x in range(xs.min(), xs.max() + 1):
        col = np.flatnonzero(mk[y_from:, x] & (sl[y_from:, x] < 62) & (ssat[y_from:, x] < 48))
        if len(col):
            sole[x] = y_from + col[0]
    # the sole is a straight line: fit one to the middle of the skate, throwing out columns where something else dark was found
    good = np.flatnonzero(~np.isnan(sole))
    lo, hi = np.percentile(good, [15, 85])
    g2 = good[(good > lo) & (good < hi)]
    for _ in range(3):
        cf_ = np.polyfit(g2, sole[g2], 1)
        res = np.abs(np.polyval(cf_, g2) - sole[g2])
        g2 = g2[res < max(2.0, 2.5 * np.median(res))]
    sole = np.polyval(cf_, np.arange(W * P)).astype(np.float32)
    gear = mk & (np.arange(H * P)[:, None] >= sole[None, :])
    gear = cv2.morphologyEx(gear.astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)) > 0
    boot = mk & ~gear
    ZONES["boot" + tag] = (boot, "boot", mk)
    ZONES["gear" + tag] = (gear, "gear", mk)
    PL[nm]["sole_y"] = [float(sole[int(PL[nm]["ox"] * P + 20)] / P), float(sole[int(PL[nm]["x1"] * P - 20)] / P)]
ZONES["cat"] = (THING["cat"], "cat", THING["cat"])
KZ = dict(boot=11, gear=9, cat=13)
UNION = THING["rear"] | THING["front"] | THING["cat"]


def feat(c):
    c = np.asarray(c, np.float32)
    l = c @ LUM
    return np.stack([l, 2.2 * (c[..., 0] - c[..., 1]), 2.2 * (c[..., 1] - c[..., 2])], -1)


def kmeans(px, k):
    sub = px[rng.choice(len(px), min(len(px), 50000), replace=False)]
    fs = feat(sub)
    pick = [int(rng.integers(len(sub)))]            # start from colours as far apart as can be found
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
    return cen[np.argsort(cen @ LUM)]


def grid(img, cen, x0, y0, x1, y1, d):
    ys, xs = np.arange(y0, y1, d), np.arange(x0, x1, d)
    c = img[np.ix_(np.clip((ys * P).astype(int), 0, H * P - 1), np.clip((xs * P).astype(int), 0, W * P - 1))]
    return ((feat(c)[:, :, None] - feat(cen)[None, None]) ** 2).sum(-1).argmin(-1)


def rows(a):
    return "{" + ",".join('"' + "".join(chr(97 + v) for v in r) + '"' for r in a) + "}"


def outlines(mk, eps=0.7):
    cs, _ = cv2.findContours(mk.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    return [cv2.approxPolyDP(c, eps * P, True)[:, 0] / P for c in cs if cv2.contourArea(c) >= 30 * P * P]


def lua_poly(pts):
    return "{" + ",".join("{%.1f,%.1f}" % (x, y) for x, y in pts) + "}"


heavy = cv2.GaussianBlur(ref, (0, 0), 4.0)
# inside a thing the heavy blur must not drink the paper round it: blur thing-only colour and divide by blurred cover
_cov = cv2.GaussianBlur(UNION.astype(np.float32), (0, 0), 4.0)
heavy = cv2.GaussianBlur(ref * UNION[..., None], (0, 0), 4.0) / np.maximum(_cov, 1e-3)[..., None]
CEN = {}
for mx in ("boot", "gear", "cat"):
    px = np.concatenate([soft[z] for zn, (z, m_, _) in ZONES.items() if m_ == mx])
    CEN[mx] = kmeans(px, KZ[mx])
    print(mx, [tuple(int(v) for v in c) for c in CEN[mx]])
L = ["-- written by build.py: do not edit", "F = {}"]
targets = ""
for mx in ("boot", "gear", "cat"):
    targets += "".join(f"{mx}{j:02d}: {int(round(c[0]))},{int(round(c[1]))},{int(round(c[2]))}\n" for j, c in enumerate(CEN[mx]))
for zn, (zm, mx, thing) in ZONES.items():
    cen = CEN[mx]
    ys_, xs_ = np.nonzero(zm)
    x0, y0, x1, y1 = max(0, xs_.min() // P - 4), max(0, ys_.min() // P - 4), min(W, xs_.max() // P + 5), min(H, ys_.max() // P + 5)
    inz = zm[np.ix_((np.arange(y0, y1, 1.0) * P).astype(int), (np.arange(x0, x1, 1.0) * P).astype(int))]
    zu = zm.astype(np.uint8)
    _mb = cv2.GaussianBlur(thing.astype(np.float32), (0, 0), 4.0)             # its slope points into the thing: minus it is the way out
    OGX, OGY = cv2.Sobel(_mb, cv2.CV_32F, 1, 0, ksize=5), cv2.Sobel(_mb, cv2.CV_32F, 0, 1, ksize=5)
    rim_px = zu & ~cv2.erode(zu, np.ones((3, 3), np.uint8)) & cv2.dilate((~thing).astype(np.uint8), np.ones((5, 5), np.uint8))
    rys, rxs = np.nonzero(rim_px)
    rim = []
    if len(rys):
        for k in rng.choice(len(rys), max(1, int(len(rys) / (1.6 * P))), replace=False):
            y_, x_ = rys[k], rxs[k]
            nx, ny = -OGX[y_, x_], -OGY[y_, x_]
            q = float(np.hypot(nx, ny))
            if q > 1e-6:
                rim.append("{%.1f,%.1f,%.2f,%.2f}" % (x_ / P, y_ / P, nx / q, ny / q))
    # a few places well inside the zone, to ask whether its paint is dry
    din = ndi.distance_transform_edt(zm)
    at = []
    for _ in range(6):
        j = np.unravel_index(np.argmax(din), din.shape)
        at.append("{%.0f,%.0f}" % (j[1] / P, j[0] / P))
        din[max(0, j[0] - 60 * P):j[0] + 60 * P, max(0, j[1] - 60 * P):j[1] + 60 * P] = 0
        if din.max() < 2 * P:
            break
    L.append("F.%s = {mx=\"%s\", n=%d, x0=%d, y0=%d, flow=%.3f, fine={d=1.0, rows=%s}, mass={d=2.0, rows=%s}, inz={d=1.0, rows={%s}}, rim={%s}, out={%s}, at={%s}}" % (
        zn, mx, KZ[mx], x0, y0, dict(boot=1.0, gear=0.0, cat=np.pi / 2)[mx], rows(grid(soft, cen, x0, y0, x1, y1, 1.0)), rows(grid(heavy, cen, x0, y0, x1, y1, 2.0)),
        ",".join('"' + "".join("1" if v else "0" for v in r) + '"' for r in inz), ",".join(rim), ",".join(lua_poly(q) for q in outlines(zm)), ",".join(at)))
    print(zn, "share", round(float(zm.mean()), 4), "rim", len(rim), "at", at)

# which way the strokes run: across the strongest change of tone, smoothed; where that says nothing, the zone's own way
lumr = cv2.GaussianBlur(ref @ LUM, (0, 0), 1.0)
gx, gy = cv2.Sobel(lumr, cv2.CV_32F, 1, 0, ksize=3), cv2.Sobel(lumr, cv2.CV_32F, 0, 1, ksize=3)
inner_m = cv2.erode(UNION.astype(np.uint8), np.ones((7, 7), np.uint8)).astype(np.float32)
Jxx, Jyy, Jxy = [cv2.GaussianBlur(q * inner_m, (0, 0), 4.0) for q in (gx * gx, gy * gy, gx * gy)]
theta = 0.5 * np.arctan2(2 * Jxy, Jxx - Jyy) + np.pi / 2
coh = np.sqrt((Jxx - Jyy) ** 2 + 4 * Jxy ** 2) / (Jxx + Jyy + 1e-3)
AD = 4
ix = np.ix_((np.arange(0, H, AD) * P).astype(int), (np.arange(0, W, AD) * P).astype(int))
L.append("F.ang = {d=%d, rows={" % AD + ",".join("{" + ",".join("%.2f" % v for v in r) + "}" for r in theta[ix]) + "}}")
L.append("F.coh = {d=%d, rows={" % AD + ",".join("{" + ",".join("%.2f" % v for v in r) + "}" for r in coh[ix]) + "}}")
for nm in ("rear", "front", "cat"):
    L.append("F.out_%s = {%s}" % (nm, ",".join(lua_poly(q) for q in outlines(THING[nm], eps=0.5))))

# THE EDGE OF A HARD THING (a boot, a wheel) is drawn along, in long strokes. Short separate strokes made bumps at
# regular intervals along the helmet (he circled those too). Walk each skate's outline, ask every two units which
# zone and which mix lie three units inside, smooth that along the outline, and cut it into runs of one mix.
zone_id = np.full((H * P, W * P), -1, np.int16)
ZN = list(ZONES)
for i, zn in enumerate(ZN):
    zone_id[ZONES[zn][0]] = i
MASSK = {}
for i, zn in enumerate(ZN):
    cen = CEN[ZONES[zn][1]]
    MASSK[i] = ((feat(heavy)[:, :, None] - feat(cen)[None, None]) ** 2).sum(-1).argmin(-1) if zn != "cat" else None
runs_out = []
for nm in ("rear", "front"):
    mk = THING[nm].astype(np.uint8)
    blur = cv2.GaussianBlur(mk.astype(np.float32), (0, 0), 3.0)
    gxm, gym = cv2.Sobel(blur, cv2.CV_32F, 1, 0, ksize=5), cv2.Sobel(blur, cv2.CV_32F, 0, 1, ksize=5)
    cs_, _ = cv2.findContours(mk, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    c = max(cs_, key=cv2.contourArea)[:, 0].astype(np.float32)
    # the outline itself, smoothed along its length (it is a staircase of pixels), sampled every two units
    k5 = np.ones(9, np.float32) / 9
    cx = np.convolve(np.concatenate([c[-8:, 0], c[:, 0], c[:8, 0]]), k5, "same")[8:-8]
    cy = np.convolve(np.concatenate([c[-8:, 1], c[:, 1], c[:8, 1]]), k5, "same")[8:-8]
    seg = np.hypot(np.diff(cx, append=cx[0]), np.diff(cy, append=cy[0]))
    dist = np.concatenate([[0], np.cumsum(seg)])[:-1]
    at_ = np.arange(0, dist[-1], 2.0 * P)
    px, py = np.interp(at_, dist, cx), np.interp(at_, dist, cy)
    labs, pts = [], []
    for x_, y_ in zip(px, py):
        xi, yi = int(np.clip(x_, 0, W * P - 1)), int(np.clip(y_, 0, H * P - 1))
        nx, ny = gxm[yi, xi], gym[yi, xi]
        q = float(np.hypot(nx, ny)) or 1.0
        nx, ny = nx / q, ny / q                                     # into the thing
        lab_ = (-1, -1)
        for depth in (3.0, 2.0, 4.5, 1.2):
            xs_, ys_ = int(x_ + nx * depth * P), int(y_ + ny * depth * P)
            if 0 <= xs_ < W * P and 0 <= ys_ < H * P and zone_id[ys_, xs_] >= 0 and ZN[zone_id[ys_, xs_]].endswith("A" if nm == "rear" else "B"):
                zi = int(zone_id[ys_, xs_]); lab_ = (zi, int(MASSK[zi][ys_, xs_])); break
        labs.append(lab_); pts.append((x_ / P + nx * 0.9, y_ / P + ny * 0.9))      # the stroke's middle runs 0.9 units inside the outline
    # a single odd sample between two alike takes their label
    n_ = len(labs)
    for _ in range(2):
        for i in range(n_):
            a, b = labs[i - 1], labs[(i + 1) % n_]
            if a == b and labs[i] != a:
                labs[i] = a
    i = 0
    start = next((j for j in range(n_) if labs[j] != labs[j - 1]), 0)
    order = [(start + j) % n_ for j in range(n_)]
    run = [order[0]]
    for j in order[1:] + [None]:
        if j is not None and labs[j] == labs[run[0]] and len(run) < 22:
            run.append(j)
        else:
            if labs[run[0]][0] >= 0:
                nxt = j if j is not None else order[0]
                ext = run + [nxt]                                       # one sample into the next run, so that no gap is left
                runs_out.append('{z="%s", k=%d, pts={%s}}' % (ZN[labs[run[0]][0]], labs[run[0]][1], ",".join("{%.1f,%.1f}" % pts[q_] for q_ in ext)))
            if j is not None:
                run = [j]
L.append("F.edges = {" + ",".join(runs_out) + "}")
print("edge runs:", len(runs_out))
(HERE / "chunks/00f-fields.lua").write_text("\n".join(L) + "\n")
targets += ("ink: 28,33,41\ninkl: 58,66,80\nhl: 226,212,194\n"
            "lace: 196,46,42\nlaced: 124,28,30\nlacel: 226,98,84\n"
            "sh1: 226,208,188\nsh2: 192,172,154\nsh3: 128,110,98\n"
            "eye: 92,138,192\nwheeld: 84,36,40\nwheelm: 128,74,72\n")
(HERE / "targets.txt").write_text(targets)
json.dump(PL, open(HERE / "points.json", "w"), indent=1, default=float)
# the zones, coloured, to look at
zc = dict(bootA=(40, 90, 200), gearA=(150, 150, 160), bootB=(60, 120, 220), gearB=(120, 120, 130), cat=(200, 170, 130))
zimg = np.zeros((H * P, W * P, 3), np.uint8) + PAPER.astype(np.uint8)
for zn, (zm, _, _) in ZONES.items():
    zimg[zm] = zc[zn]
Image.fromarray(zimg).resize((W, H), Image.NEAREST).save(HERE / "attempts/zones.jpg", quality=90)
