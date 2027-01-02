"""The head, for a folded-paper creature made in turns with Kit (umbrella makers' round 36, 26 Dec 2026).

    uv run -q --no-project --with numpy --with pillow --with scipy --with opencv-python-headless python build.py

A hare's head from one photograph (looking/h4.jpg), set on cream paper, and one thing that is mine: a third ear,
half as long again as an ear should be, hanging from the nape past the fold. Writes ref.png (what the brush is asked
for, 2 px a canvas unit), targets.txt (the colours to mix), chunks/00f-fields.lua (which mix and which way the fur
runs at each place, and the outlines).
"""
import numpy as np, cv2, json
from PIL import Image
from scipy import ndimage as ndi

P = 2                        # px per canvas unit in the reference
W, H = 1000, 700             # the fold, in canvas units
S = 0.53                     # canvas units per photo px
OX, OY = 335, 28             # where photo (380, 60) lands
K = 14
PAPER = (226, 216, 194)
rng = np.random.default_rng(7)

ph = np.array(Image.open("looking/h4.jpg").convert("RGB")).astype(np.float32)
# the photograph ends at the chest: carry its fur on downward, each new row one of the last six, slipped a little
PH0 = ph.shape[0]
ext = np.stack([np.roll(ph[PH0 - 1 - int(rng.integers(0, 6))], int(rng.integers(-2, 3)), axis=0) for _ in range(70)])
ph = np.concatenate([ph, ext], 0)
PH, PW = ph.shape[:2]
r, g, b = ph[..., 0], ph[..., 1], ph[..., 2]
bl = cv2.GaussianBlur(ph, (0, 0), 3.0)
green = (bl[..., 1] > bl[..., 0] + 6) & (bl[..., 1] > bl[..., 2] + 14)
# the grass is whatever green reaches the photograph's border; anything green inside the animal is the animal
nb, labg = cv2.connectedComponents(green.astype(np.uint8))
edge = np.unique(np.concatenate([labg[0], labg[-1], labg[:, 0], labg[:, -1]]))
grass = np.isin(labg, edge[edge > 0])
keep = np.zeros((PH, PW), np.uint8)
poly_keep = np.array([(392, 15), (840, 15), (840, 560), (1240, 800), (1240, 1140), (1100, 1150), (960, 1140), (850, 1120), (800, 1180), (752, 1275), (745, PH), (548, PH), (556, 1150), (578, 1010), (590, 880),
                      (572, 760), (585, 640), (520, 560), (392, 300)], np.int32)
cv2.fillPoly(keep, [poly_keep], 1)
hare = (~grass & (keep > 0)).astype(np.uint8)
hare = cv2.morphologyEx(hare, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8))
n, lab, stats, _ = cv2.connectedComponentsWithStats(hare)
hare = (lab == 1 + np.argmax(stats[1:, cv2.CC_STAT_AREA]))
hare = ndi.binary_fill_holes(hare).astype(np.uint8)
hare = cv2.morphologyEx(hare, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (41, 41)))      # the slot of grass under the jaw is its shadow
hare = hare & keep
hare = cv2.erode(hare, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))                                # the rim is half grass

# the near ear alone, for the third one
ear = np.zeros((PH, PW), np.uint8)
cv2.fillPoly(ear, [np.array([(400, 40), (520, 28), (625, 150), (668, 330), (662, 520), (640, 600), (596, 560), (520, 470), (450, 300), (408, 150)], np.int32)], 1)
ear = ear & hare


# the slide has gone teal in its darks and the grass is in the greys. A decision, not a measurement: the black of the
# ear's lining is a neutral black, and the animal is a warm one.
lumo = ph @ np.array([0.3, 0.59, 0.11], np.float32)
keepc = np.clip((lumo - 20) / 110, 0.25, 1.0)[..., None]            # how much of its own colour a tone keeps
phc = lumo[..., None] + (ph - lumo[..., None]) * keepc
phc[..., 1] = np.minimum(phc[..., 1], phc[..., 0])                 # no fur is greener than it is red: that was the grass
phc = np.clip(phc * np.array([1.09, 1.0, 0.89], np.float32), 0, 255)


def warp(src, M, flags=cv2.INTER_LINEAR):
    return cv2.warpAffine(src, M, (W * P, H * P), flags=flags, borderMode=cv2.BORDER_CONSTANT, borderValue=0)


# the head: photo px -> reference px
Mh = np.array([[S * P, 0, (OX - 380 * S) * P], [0, S * P, (OY - 60 * S) * P]], np.float32)
head_rgb = warp(phc, Mh)
head_m = warp(hare.astype(np.float32), Mh) > 0.5

# the third ear: turned about its base to hang from the nape, down and a little back, 1.5 times too long
base_p, tip_p = np.array([655.0, 585.0]), np.array([440.0, 50.0])
base_c = np.array([OX + (604 - 380) * S, OY + (655 - 60) * S])
tip_c = np.array([292.0, 772.0])
v0, v1 = tip_p - base_p, tip_c - base_c
k = np.linalg.norm(v1) / np.linalg.norm(v0)
a = np.arctan2(v1[1], v1[0]) - np.arctan2(v0[1], v0[0])
R = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]]) * k * P
t = base_c * P - R @ base_p
Me = np.hstack([R, t[:, None]]).astype(np.float32)
ear_rgb = warp(phc, Me)
ear_m = warp(ear.astype(np.float32), Me) > 0.5
EAR_TOO_LONG = k / S

ref = np.zeros((H * P, W * P, 3), np.float32) + np.array(PAPER, np.float32)
ref[ear_m] = ear_rgb[ear_m]
ref[head_m] = head_rgb[head_m]
mask = ear_m | head_m
Image.fromarray(ref.clip(0, 255).astype(np.uint8)).save("ref.png")
Image.fromarray(ref.clip(0, 255).astype(np.uint8)).resize((W, H), Image.LANCZOS).save("ref-1000.jpg", quality=90)

# the colours: k-means over the hare's own pixels, lightly blurred
soft = cv2.GaussianBlur(ref, (0, 0), 1.2)
px = soft[mask]
def feat(c):
    c = np.asarray(c, np.float32)
    l = c @ np.array([0.3, 0.59, 0.11], np.float32)
    return np.stack([l, 2.6 * (c[..., 0] - c[..., 1]), 2.6 * (c[..., 1] - c[..., 2])], -1)


sub = px[rng.choice(len(px), 60000, replace=False)]
fs = feat(sub)
cen = sub[rng.choice(len(sub), K, replace=False)].copy()
for _ in range(60):
    d = ((fs[:, None] - feat(cen)[None]) ** 2).sum(-1)
    lab_ = d.argmin(1)
    for j in range(K):
        if (lab_ == j).any():
            cen[j] = sub[lab_ == j].mean(0)
cen = cen[np.argsort(cen @ [0.3, 0.59, 0.11])]
TARGET_HEAD = ("".join(f"f{j:02d}: {int(round(c[0]))},{int(round(c[1]))},{int(round(c[2]))}\n" for j, c in enumerate(cen))
                               + "cord: 172,38,30\ncordd: 96,20,22\ncordl: 214,92,62\nwhd: 150,134,112\nglint: 232,226,226\nrim: 34,26,20\n")
print("centres:", [tuple(int(v) for v in c) for c in cen])


def index_grid(img, d):
    ys = np.arange(0, H, d)
    xs = np.arange(0, W, d)
    yy, xx = np.meshgrid(np.clip((ys * P).astype(int), 0, H * P - 1), np.clip((xs * P).astype(int), 0, W * P - 1), indexing="ij")
    c = img[yy, xx]
    return ((feat(c)[:, :, None] - feat(cen)[None, None]) ** 2).sum(-1).argmin(-1), mask[yy, xx]


fine, fm = index_grid(soft, 1.0)

# the eye is a zone with a finer field and its own colours
EX0, EY0, EX1, EY1, ED = 529, 370, 597, 434, 0.5
eyepx = ref[EY0 * P:EY1 * P, EX0 * P:EX1 * P].reshape(-1, 3)
KE = 8
ecen = eyepx[rng.choice(len(eyepx), KE, replace=False)].copy()
fe = feat(eyepx)
for _ in range(60):
    le = ((fe[:, None] - feat(ecen)[None]) ** 2).sum(-1).argmin(1)
    for j in range(KE):
        if (le == j).any():
            ecen[j] = eyepx[le == j].mean(0)
ecen = ecen[np.argsort(ecen @ [0.3, 0.59, 0.11])]
eys, exs = np.arange(EY0, EY1, ED), np.arange(EX0, EX1, ED)
ec = ref[np.ix_((eys * P).astype(int), (exs * P).astype(int))]
eye_idx = ((feat(ec)[:, :, None] - feat(ecen)[None, None]) ** 2).sum(-1).argmin(-1)
print("eye centres:", [tuple(int(v) for v in c) for c in ecen])
mass, mm = index_grid(cv2.GaussianBlur(ref, (0, 0), 5.0), 2.0)

# which way the fur runs: across the strongest change of tone, smoothed over two units
lum = cv2.GaussianBlur(ref @ np.array([0.3, 0.59, 0.11], np.float32), (0, 0), 1.0)
gx, gy = cv2.Sobel(lum, cv2.CV_32F, 1, 0, ksize=3), cv2.Sobel(lum, cv2.CV_32F, 0, 1, ksize=3)
mf = mask.astype(np.float32)
inner = cv2.erode(mask.astype(np.uint8), np.ones((7, 7), np.uint8)).astype(np.float32)      # the outline's own edge is not fur
sig = 5.0
Jxx, Jyy, Jxy = [cv2.GaussianBlur(q * inner, (0, 0), sig) for q in (gx * gx, gy * gy, gx * gy)]
theta = 0.5 * np.arctan2(2 * Jxy, Jxx - Jyy) + np.pi / 2
coh = np.sqrt((Jxx - Jyy) ** 2 + 4 * Jxy ** 2) / (Jxx + Jyy + 1e-3)
AD = 4
ays, axs = np.arange(0, H, AD), np.arange(0, W, AD)
A = theta[np.ix_((ays * P).astype(int), (axs * P).astype(int))]
C = coh[np.ix_((ays * P).astype(int), (axs * P).astype(int))]


def outlines(m, eps=0.8):
    cs, hier = cv2.findContours(m.astype(np.uint8), cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    out, holes = [], []
    for c, hh in zip(cs, hier[0]):
        if cv2.contourArea(c) < 60 * P * P:
            continue
        pts = cv2.approxPolyDP(c, eps * P, True)[:, 0] / P
        (holes if hh[3] >= 0 else out).append(pts)
    return out, holes


def lua_poly(pts):
    return "{" + ",".join("{%.1f,%.1f}" % (x, y) for x, y in pts) + "}"


ho, hh = outlines(head_m)
eo, eh = outlines(ear_m)
L = ["-- written by build.py: do not edit", "F = {}",
     "F.cen = {" + ",".join("{%d,%d,%d}" % tuple(int(round(v)) for v in c) for c in cen) + "}",
     "F.fine = {d=1.0, rows={" + ",".join('"' + "".join(chr(97 + v) for v in row) + '"' for row in fine) + "}}",
     "F.mass = {d=2.0, rows={" + ",".join('"' + "".join(chr(97 + v) for v in row) + '"' for row in mass) + "}}",
     "F.ang = {d=%d, rows={" % AD + ",".join("{" + ",".join("%.2f" % v for v in row) + "}" for row in A) + "}}",
     "F.coh = {d=%d, rows={" % AD + ",".join("{" + ",".join("%.2f" % v for v in row) + "}" for row in C) + "}}",
     "F.eye = {x0=%d, y0=%d, d=%.1f, rows={" % (EX0, EY0, ED) + ",".join('"' + "".join(chr(97 + v) for v in row) + '"' for row in eye_idx) + "}}",
     "F.head = {" + ",".join(lua_poly(p) for p in ho) + "}", "F.head_holes = {" + ",".join(lua_poly(p) for p in hh) + "}",
     "F.ear = {" + ",".join(lua_poly(p) for p in eo) + "}", "F.ear_holes = {" + ",".join(lua_poly(p) for p in eh) + "}"]
import os
os.makedirs("chunks", exist_ok=True)
open("targets.txt", "w").write(TARGET_HEAD + "".join(f"e{j}: {int(round(c[0]))},{int(round(c[1]))},{int(round(c[2]))}\n" for j, c in enumerate(ecen)))
open("chunks/00f-fields.lua", "w").write("\n".join(L) + "\n")
pt = lambda p: [round(float(OX + (p[0] - 380) * S), 1), round(float(OY + (p[1] - 60) * S), 1)]
info = dict(eye=pt((810, 765)), nose=pt((1175, 990)), mouth=pt((1128, 1042)), chin=pt((1090, 1120)), ear_base=[float(v) for v in base_c],
            ear_times_too_long=round(float(EAR_TOO_LONG), 2), head_outlines=len(ho), head_holes=len(hh), ear_outlines=len(eo),
            share_of_fold=round(float(mask.mean()), 3))
json.dump(info, open("points.json", "w"), indent=1)
print(info)
# what crosses the fold's bottom edge
row = mask[-2 * P]
runs = np.flatnonzero(np.diff(np.concatenate([[0], row.astype(int), [0]])))
print("crossing the bottom edge (canvas x):", [(int(a / P), int(b / P)) for a, b in zip(runs[::2], runs[1::2])])
