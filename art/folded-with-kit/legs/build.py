"""The legs: fold 3 of the creature made in turns with Kit (umbrella makers' round 36, 26 Dec 2026).

    uv run -q --no-project --with numpy --with pillow --with scipy --with opencv-python-headless python build.py

Begun from the bottom 60 rows of Kit's block print (../kit/strip-0.png) and nothing else of the middle. Three things
cross that edge: a black band (x 347 to 545 px), a buff band (661 to 873) and my red cord, twisted now (1033 to 1050).

What I made of them: the two bands are a hen's feathered thighs, narrowing to a rooster's shanks and feet (from one
photograph); the cord is a lead, and at the end of it is a young tortoise (from another), tied round the shell like a
parcel. One thing is wrong on purpose: the head looks to our right and so does the tortoise, and the feet are walking
left.

Writes ref.png (what the brush is asked for, 2 px a canvas unit), targets.txt (the colours to mix),
chunks/00f-fields.lua (which mix and which way the strokes run at each place, the outlines, and the marks made by hand).
"""
import numpy as np, cv2, json
from PIL import Image
from scipy import ndimage as ndi

P = 2
W, H = 1000, 700
PAPER = np.array([248, 231, 211], np.float32)      # the sheet as the easel paints it, measured off ../out/head-1.png
PX = 1.5                                           # picture px per canvas unit
rng = np.random.default_rng(11)
LUM = np.array([0.3, 0.59, 0.11], np.float32)

ref = np.zeros((H * P, W * P, 3), np.float32) + PAPER
masks = {}


def put(rgb, m, name):
    ref[m] = rgb[m]
    for k in masks:
        masks[k] &= ~m
    masks[name] = m.copy()


# ---- the shanks and feet: one rooster's, mirrored, so they walk to our left
d = np.load("cut-legs.npz"); lrgb, lab, (LX0, LY0) = d["rgb"].astype(np.float32), d["lab"], d["origin"]
SLEG = 1.3                                         # canvas units per photograph px
GROUND = 571.0


def leg(comp_bbox, top_x_photo, ax, name):
    """One leg: the component whose bbox starts at comp_bbox (photo px), mirrored about top_x_photo, set at canvas x=ax, feet on GROUND."""
    n = lab.max()
    ids = [i for i in range(1, n + 1) if (lab == i).sum() > 400]
    pick = None
    for i in ids:
        ys, xs = np.nonzero(lab == i)
        if abs(xs.min() + LX0 - comp_bbox[0]) < 6 and abs(ys.min() + LY0 - comp_bbox[1]) < 6:
            pick = i; bottom = ys.max() + LY0
    m = (lab == pick).astype(np.uint8)
    m = cv2.erode(m, np.ones((3, 3), np.uint8))                                   # the rim is half asphalt
    ay = GROUND - (bottom - comp_bbox[1]) * SLEG
    # photo (x, y) -> reference px: x mirrored
    M = np.array([[-SLEG * P, 0, (ax + (top_x_photo - LX0) * SLEG) * P], [0, SLEG * P, (ay - (comp_bbox[1] - LY0) * SLEG) * P]], np.float32)
    rgb = cv2.warpAffine(lrgb, M, (W * P, H * P), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    mm = cv2.GaussianBlur(cv2.warpAffine(m.astype(np.float32), M, (W * P, H * P), flags=cv2.INTER_LINEAR), (0, 0), 2.5) > 0.5      # no stair steps
    # the photograph is in blue shade: warm it, and lift it a little
    rgb = np.clip(rgb * np.array([1.10, 1.02, 0.86], np.float32) + 6, 0, 255)
    put(rgb, mm, name)
    return ay


AY_B = leg((842, 1081), 862, 332, "shank_b")       # the striding one, under the black thigh
AY_F = leg((676, 1037), 742, 500, "shank_f")       # the upright one, under the buff thigh
print("shank tops at y", round(AY_B), round(AY_F))


# ---- the thighs: Kit's two bands carried on down as feathers, narrowing to a hem the shank comes out of
def edge(pts, y):
    pts = np.array(pts, np.float32)
    return float(np.interp(y, pts[:, 1], pts[:, 0]))


BLACK = dict(left=[(231.3, 0), (240, 60), (262, 150), (288, 235), (302, 305)], right=[(363.3, 0), (365, 120), (363, 220), (358, 305)], hem=305)
BUFF = dict(left=[(440.7, 0), (447, 80), (459, 200), (473, 350)], right=[(582, 0), (578, 100), (561, 230), (529, 350)], hem=350)


def feather_poly(x, y, L, w, lean):
    """A feather whose tip is at (x, y), L long, w wide, its quill leaning by `lean` radians from straight up."""
    t = np.linspace(0, 1, 9)
    hw = w * 0.5 * (4 * t ** 1.5 * (1 - t ** 1.5)) ** 0.55
    cx, cy = x + np.sin(lean) * L * (1 - t), y - np.cos(lean) * L * (1 - t)       # t=1 is the tip
    nx, ny = np.cos(lean), np.sin(lean)
    a = np.stack([cx - nx * hw, cy - ny * hw], 1); b = np.stack([cx + nx * hw, cy + ny * hw], 1)
    return np.concatenate([a, b[::-1]]) * P


def thigh(T, colour, name):
    canvas = np.zeros((H * P, W * P, 3), np.float32)
    m = np.zeros((H * P, W * P), np.uint8)
    poly = np.array(T["left"] + T["right"][::-1], np.float32) * P
    cv2.fillPoly(m, [poly.astype(np.int32)], 1)
    base = np.array(colour(0, 0.5, 0)[0], np.float32)
    canvas[m > 0] = base
    ys = np.arange(T["hem"] + 16, 4, -7.5)                                         # bottom row first: upper feathers lie over lower ones
    for y in ys:
        xl, xr = edge(T["left"], min(y, T["hem"])), edge(T["right"], min(y, T["hem"]))
        wid = xr - xl
        w = float(np.clip(wid / 6.5, 8.5, 15))
        n = max(2, int(round(wid / (w * 0.72))))
        off = rng.uniform(0, 1)
        for i in range(n + 1):
            u = (i + off) / (n + 1)
            x = xl + u * wid + rng.normal(0, 1.2)
            if x < xl - 1 or x > xr + 1:
                continue
            L = w * rng.uniform(2.1, 2.9)
            lean = (u - 0.5) * -0.22 + rng.normal(0, 0.07)
            body, tip, bar = colour(y, u, rng.uniform())
            pl = feather_poly(x, y + rng.normal(0, 1.5), L, w * rng.uniform(0.85, 1.1), lean)
            sh = pl + np.array([0, 2.2 * P])                                        # its shadow on the feather under it
            under = np.zeros_like(m); cv2.fillPoly(under, [sh.astype(np.int32)], 1)
            canvas[under > 0] *= 0.72
            cv2.fillPoly(canvas, [pl.astype(np.int32)], body)
            cv2.fillPoly(m, [pl.astype(np.int32)], 1)
            # the tip: a bar or a sheen across the last third
            tp = feather_poly(x, y, L * 0.36, w * 0.8, lean)
            one = np.zeros_like(m); cv2.fillPoly(one, [pl.astype(np.int32)], 1)
            two = np.zeros_like(m); cv2.fillPoly(two, [tp.astype(np.int32)], 1)
            canvas[(one & two) > 0] = tip
            if bar is not None:                                                    # the quill, a thin line
                cv2.line(canvas, (int((x + np.sin(lean) * L * 0.85) * P), int((y - np.cos(lean) * L * 0.85) * P)), (int(x * P), int((y - 2) * P)), bar, 2, cv2.LINE_AA)
    m[: 1] = m[: 1]
    canvas = cv2.GaussianBlur(canvas, (0, 0), 1.1)
    put(canvas, m > 0, name)


def black_colour(y, u, r):
    l = 20 + 14 * r
    body = (l + 3, l, l + 1)
    sheen = l + ((8 + 16 * r) if r > 0.6 else 2)
    return body, (sheen + 2, sheen + 1, sheen + 5), None


def buff_colour(y, u, r):
    k = 0.84 + 0.22 * r
    body = (160 * k, 142 * k, 114 * k)
    if r < 0.12:                                                                  # a dark feather now and then, as Kit's black strokes
        return (70, 58, 50), (46, 38, 35), (116, 100, 84)
    tip = (134 * k, 112 * k, 84 * k)
    return body, tip, (190, 174, 144)


thigh(BLACK, black_colour, "black")
thigh(BUFF, buff_colour, "buff")

# The feathers themselves are the rooster's own, from the same photograph: its dark barred flank for the black thigh,
# its long hackles for the buff one, taken as tone only and given Kit's two inks. Only the hem is made up.
rooster = np.array(Image.open("../looking/rooster.jpg").convert("RGB")).astype(np.float32)


def plumage(T, name, region, ramp, ink):
    x0, y0, x1, y1 = region
    patch = cv2.GaussianBlur(rooster[y0:y1, x0:x1] @ LUM, (0, 0), 1.6)           # without the film's grain
    patch = patch / (cv2.GaussianBlur(patch, (0, 0), 28) + 1e-3)                 # the feathers, not the light that fell across them
    lo, hi = np.percentile(patch, [3, 97])
    t = np.clip((patch - lo) / (hi - lo), 0, 1)
    bx0, bx1 = int(min(p[0] for p in T["left"])) - 4, int(max(p[0] for p in T["right"])) + 4
    hh = T["hem"]
    k = max((bx1 - bx0) * P / t.shape[1], hh * P / t.shape[0])
    t = cv2.resize(t, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC)[: hh * P, : (bx1 - bx0) * P]
    xs = np.array([r[0] for r in ramp], np.float32)
    col = np.stack([np.interp(t, xs, [r[1][c] for r in ramp]) for c in range(3)], -1)
    yy = (np.arange(hh * P) / P)[:, None, None]
    wink = np.clip(1 - yy / 70.0, 0, 1) * 0.85                                  # Kit's flat ink where the band arrives
    col = col * (1 - wink) + np.array(ink, np.float32) * wink
    whem = np.clip((hh - 6 - yy) / 16.0, 0, 1)                                    # give way to the made-up hem
    sl = (slice(0, hh * P), slice(bx0 * P, bx1 * P))
    m = masks[name][sl]
    cur = ref[sl]
    cur[m] = (col * whem + cur * (1 - whem))[m]


plumage(BLACK, "black", (700, 827, 925, 1077), [(0, (14, 11, 12)), (0.45, (38, 33, 33)), (1, (112, 102, 96))], (27, 23, 25))
plumage(BUFF, "buff", (940, 660, 1400, 935), [(0, (70, 54, 40)), (0.5, (156, 138, 110)), (1, (222, 206, 174))], (166, 147, 119))

# Kit's ink where the bands arrive: the black is flat and gouged, the buff has short black strokes and a few red ones.
# The gouges and the red strokes are put on by hand (lists below); the black strokes are in the reference.
hand = dict(gouges=[], reds=[])
for _ in range(34):
    y = rng.uniform(2, 105) ** 1.0
    if rng.uniform() > 1 - y / 125:
        continue
    x = rng.uniform(edge(BLACK["left"], y) + 5, edge(BLACK["right"], y) - 5)
    L = rng.uniform(9, 26); s = rng.normal(0.06, 0.05)
    hand["gouges"].append([round(x, 1), round(y, 1), round(x + s * L, 1), round(y + L, 1)])
for _ in range(26):
    y = rng.uniform(0, 130)
    if rng.uniform() > 1 - y / 150:
        continue
    x = rng.uniform(edge(BUFF["left"], y) + 6, edge(BUFF["right"], y) - 6)
    L = rng.uniform(12, 30); s = rng.normal(-0.03, 0.05)
    cv2.line(ref, (int(x * P), int(y * P)), (int((x + s * L) * P), int((y + L) * P)), (30, 25, 26), int(rng.integers(4, 8)), cv2.LINE_AA)
for _ in range(7):
    y = rng.uniform(0, 100)
    x = rng.uniform(edge(BUFF["left"], y) + 10, edge(BUFF["right"], y) - 10)
    L = rng.uniform(14, 30)
    hand["reds"].append([round(x, 1), round(y, 1), round(x - 0.03 * L, 1), round(y + L, 1)])

# ---- the tortoise, as photographed, walking to our right
d = np.load("cut-tortoise.npz"); trgb, tm, (TX0, TY0) = d["rgb"].astype(np.float32), d["mask"].astype(np.uint8), d["origin"]
ST = 0.33
tys, txs = np.nonzero(tm)
TLEFT, TBOTTOM = 578.0, 630.0
Mt = np.array([[ST * P, 0, (TLEFT - txs.min() * ST) * P], [0, ST * P, (TBOTTOM - tys.max() * ST) * P]], np.float32)
tl = (trgb @ LUM)[..., None]
trgb = np.clip((tl / 255.0) ** 1.22 * 255.0 * (trgb / (tl + 1e-3)) * np.array([1.03, 1.0, 0.94], np.float32), 0, 255)      # its blacks stay black
tr = cv2.warpAffine(cv2.GaussianBlur(trgb, (0, 0), 0.9), Mt, (W * P, H * P), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE)
tmm = cv2.warpAffine(cv2.erode(tm, np.ones((5, 5), np.uint8)).astype(np.float32), Mt, (W * P, H * P), flags=cv2.INTER_AREA) > 0.5
put(tr, tmm, "tort")
# its head, neck and foreleg are skin and scales; the rest is shell. A hand line, read off the cut-out's view (760 wide).
skin_poly = np.array([(520, 255), (545, 215), (600, 180), (700, 195), (722, 250), (690, 300), (600, 335), (540, 340), (500, 400), (470, 452), (440, 440), (410, 395), (430, 330), (470, 290), (500, 270)], np.float32) * (1440 / 760)
sp = np.stack([Mt[0, 0] * skin_poly[:, 0] + Mt[0, 2], Mt[1, 1] * skin_poly[:, 1] + Mt[1, 2]], 1)
sk = np.zeros((H * P, W * P), np.uint8); cv2.fillPoly(sk, [sp.astype(np.int32)], 1)
masks["skin"] = masks["tort"] & (sk > 0)
masks["shell"] = masks["tort"] & ~(sk > 0)
del masks["tort"]
tp = lambda x, y: (float(Mt[0, 0] * x + Mt[0, 2]) / P, float(Mt[1, 1] * y + Mt[1, 2]) / P)      # crop px -> canvas
EYE = tp(1228, 451)                                  # read off the cut-out's view
print("tortoise: x", round(TLEFT), "to", round(TLEFT + (txs.max() - txs.min()) * ST), "y", round(TBOTTOM - (tys.max() - tys.min()) * ST), "to", TBOTTOM, "eye", [round(v) for v in EYE])

Image.fromarray(ref.clip(0, 255).astype(np.uint8)).save("ref.png")
Image.fromarray(ref.clip(0, 255).astype(np.uint8)).resize((W, H), Image.LANCZOS).save("ref-1000.jpg", quality=90)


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


soft = cv2.GaussianBlur(ref, (0, 0), 1.2)
GROUPS = dict(plume=dict(parts=["black", "buff"], K=13, tag="p"), shank=dict(parts=["shank_b", "shank_f"], K=12, tag="s", finer=True), shell=dict(parts=["shell"], K=14, tag="t", finer=True), skin=dict(parts=["skin"], K=13, tag="k", finer=True))
L = ["-- written by legs/build.py: do not edit", "F = {}"]
targets = ""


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


blur5 = cv2.GaussianBlur(ref, (0, 0), 5.0)
for g, G in GROUPS.items():
    m = np.zeros((H * P, W * P), bool)
    for p in G["parts"]:
        m |= masks[p]
    cen = kmeans(soft[m], G["K"], 7)
    ys, xs = np.nonzero(m)
    x0, y0, x1, y1 = int(xs.min() / P) - 2, max(0, int(ys.min() / P) - 2), int(xs.max() / P) + 3, min(H, int(ys.max() / P) + 3)
    # the masses are read off a blur that does not see the paper: fill outside the thing with its own mean first
    inside = blur5.copy()
    finer = (", finer=" + grid(cv2.GaussianBlur(ref, (0, 0), 0.6), cen, 0.5, x0, y0, x1, y1)) if G.get("finer") else ""
    L.append("F.%s = {K=%d, tag=\"%s\", fine=%s, mass=%s%s}" % (g, G["K"], G["tag"], grid(soft, cen, 1.0, x0, y0, x1, y1), grid(inside, cen, 2.0, x0, y0, x1, y1), finer))
    targets += "".join(f"{G['tag']}{j:02d}: {int(round(c[0]))},{int(round(c[1]))},{int(round(c[2]))}\n" for j, c in enumerate(cen))
    print(g, "centres:", [tuple(int(v) for v in c) for c in cen])
for p, m in masks.items():
    L.append("F.o_%s = {%s}" % (p, ",".join(lua_poly(q) for q in outlines(m)[:2])))

# the tortoise's eye: a zone with a finer field and its own colours
EX0, EY0, EX1, EY1, ED = int(EYE[0]) - 15, int(EYE[1]) - 13, int(EYE[0]) + 15, int(EYE[1]) + 13, 0.4
eyepx = ref[EY0 * P:EY1 * P, EX0 * P:EX1 * P].reshape(-1, 3)
ecen = kmeans(eyepx, 7, 5)
eys, exs = np.arange(EY0, EY1, ED), np.arange(EX0, EX1, ED)
ec = ref[np.ix_((eys * P).astype(int), (exs * P).astype(int))]
eidx = ((feat(ec)[:, :, None] - feat(ecen)[None, None]) ** 2).sum(-1).argmin(-1)
L.append("F.eye = {x0=%d, y0=%d, d=%.1f, cx=%.1f, cy=%.1f, rows={" % (EX0, EY0, ED, EYE[0], EYE[1]) + ",".join('"' + "".join(chr(97 + v) for v in row) + '"' for row in eidx) + "}}")
targets += "".join(f"e{j}: {int(round(c[0]))},{int(round(c[1]))},{int(round(c[2]))}\n" for j, c in enumerate(ecen))

# which way the strokes run: across the strongest change of tone, smoothed
allm = np.zeros((H * P, W * P), bool)
for m in masks.values():
    allm |= m
lum = cv2.GaussianBlur(ref @ LUM, (0, 0), 1.0)
gx, gy = cv2.Sobel(lum, cv2.CV_32F, 1, 0, ksize=3), cv2.Sobel(lum, cv2.CV_32F, 0, 1, ksize=3)
inner = cv2.erode(allm.astype(np.uint8), np.ones((7, 7), np.uint8)).astype(np.float32)
Jxx, Jyy, Jxy = [cv2.GaussianBlur(q * inner, (0, 0), 4.0) for q in (gx * gx, gy * gy, gx * gy)]
theta = 0.5 * np.arctan2(2 * Jxy, Jxx - Jyy) + np.pi / 2
coh = np.sqrt((Jxx - Jyy) ** 2 + 4 * Jxy ** 2) / (Jxx + Jyy + 1e-3)
AD = 4
ays, axs = np.arange(0, H, AD), np.arange(0, W, AD)
A = theta[np.ix_((ays * P).astype(int), (axs * P).astype(int))]
C = coh[np.ix_((ays * P).astype(int), (axs * P).astype(int))]
L.append("F.ang = {d=%d, rows={" % AD + ",".join("{" + ",".join("%.2f" % v for v in row) + "}" for row in A) + "}}")
L.append("F.coh = {d=%d, rows={" % AD + ",".join("{" + ",".join("%.2f" % v for v in row) + "}" for row in C) + "}}")
# and a finer reading of it, for the last passes over small things
Kxx, Kyy, Kxy = [cv2.GaussianBlur(q * inner, (0, 0), 1.8) for q in (gx * gx, gy * gy, gx * gy)]
th2 = 0.5 * np.arctan2(2 * Kxy, Kxx - Kyy) + np.pi / 2
co2 = np.sqrt((Kxx - Kyy) ** 2 + 4 * Kxy ** 2) / (Kxx + Kyy + 1e-3)
AD2 = 2
ays, axs = np.arange(0, H, AD2), np.arange(0, W, AD2)
A2 = th2[np.ix_((ays * P).astype(int), (axs * P).astype(int))]
C2 = co2[np.ix_((ays * P).astype(int), (axs * P).astype(int))]
L.append("F.ang2 = {d=%d, rows={" % AD2 + ",".join("{" + ",".join("%.1f" % v for v in row) + "}" for row in A2) + "}}")
L.append("F.coh2 = {d=%d, rows={" % AD2 + ",".join("{" + ",".join("%.1f" % v for v in row) + "}" for row in C2) + "}}")

# ---- the lead: from where Kit's cord crosses the fold, leaning right, to the top of the shell; round the shell; a bow
col = lambda x: np.flatnonzero((masks["shell"] | masks["skin"])[:, int(x * P)]) / P
TIE_X = TLEFT + 0.40 * (txs.max() - txs.min()) * ST
top = col(TIE_X).min()
tie = (TIE_X, top + 1.5)
# the band round the shell follows a seam between two plates: down the near side, bowed toward the tail, to the rim
rim = tp(468, 640)
band = [tie, (tie[0] - 10, tie[1] + 0.36 * (rim[1] - tie[1])), (tie[0] - 14, tie[1] + 0.68 * (rim[1] - tie[1])), (rim[0], rim[1])]
hand["lead"] = [[694.3, 0]] + [[round(694.3 + (tie[0] - 694.3) * (t ** 0.9), 1), round(tie[1] * t, 1)] for t in (0.16, 0.36, 0.58, 0.8, 0.93)] + [[tie[0], tie[1]]]
hand["band"] = [[round(float(a), 1), round(float(b), 1)] for a, b in band]
hand["tie"] = [round(float(tie[0]), 1), round(float(tie[1]), 1)]
hand["ground"] = GROUND
hand["tort_bottom"] = TBOTTOM
for k, v in hand.items():
    L.append("F.%s = %s" % (k, json.dumps(v).replace("[", "{").replace("]", "}")))
print("tie at", hand["tie"], "band", hand["band"], "gouges", len(hand["gouges"]), "reds", len(hand["reds"]))

targets += "cord: 172,38,30\ncordd: 96,20,22\ncordl: 214,92,62\npaper: 244,228,208\nglint: 232,226,226\n"
open("targets.txt", "w").write(targets)
import os
os.makedirs("chunks", exist_ok=True)
open("chunks/00f-fields.lua", "w").write("\n".join(L) + "\n")
json.dump(dict(hand=hand, eye=EYE, shank_tops=[AY_B, AY_F], parts={k: int(v.sum()) for k, v in masks.items()}), open("points.json", "w"), indent=1)
# a view with the lead drawn in, to look at before any paint
v = ref.copy()
for a, b in zip(hand["lead"][:-1], hand["lead"][1:]):
    cv2.line(v, (int(a[0] * P), int(a[1] * P)), (int(b[0] * P), int(b[1] * P)), (172, 38, 30), 9, cv2.LINE_AA)
for a, b in zip(hand["band"][:-1], hand["band"][1:]):
    cv2.line(v, (int(a[0] * P), int(a[1] * P)), (int(b[0] * P), int(b[1] * P)), (172, 38, 30), 9, cv2.LINE_AA)
for g in hand["gouges"]:
    cv2.line(v, (int(g[0] * P), int(g[1] * P)), (int(g[2] * P), int(g[3] * P)), (244, 228, 208), 2, cv2.LINE_AA)
for g in hand["reds"]:
    cv2.line(v, (int(g[0] * P), int(g[1] * P)), (int(g[2] * P), int(g[3] * P)), (184, 44, 37), 5, cv2.LINE_AA)
kit = np.array(Image.open("../kit/strip-0.png").convert("RGB").resize((W * P, int(60 * P / PX)), Image.LANCZOS)).astype(np.float32)
Image.fromarray(np.concatenate([kit, v], 0).clip(0, 255).astype(np.uint8)).resize((W, H + 40), Image.LANCZOS).save("attempts/mock.jpg", quality=88)
