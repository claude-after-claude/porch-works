"""Where is something far painted over something near?  (Clement, 27 Dec: "layouts issues that should have been detected")

Inside the mask of a NEAR thing the painting should look like the reference. This finds the places where it does not:
connected patches inside the mask where the paint is lighter (or darker) than the reference by more than --by.

  python over.py CANVAS.png [--by 22] [--min 24] [--run 3] [--out marked.jpg] [--hand out/far-hand.json] [--far out/far.npz]

Two tests, both about depth, which I can compute and cannot see (six looks of mine, two cold lookers and neon all
missed what Clement circled at a glance):
  1. thick wood (out/far.npz, kind 10) is nearer than any house: inside its mask the paint must be the reference's.
  2. every branch is nearer than any board drawn by hand over there (out/far-hand.json): where they cross, the branch
     must be the one that shows.
Tested on the sixth canvas against his five circles (attempts/check27/): it finds the five and three more.
Run it after every whole canvas and every rehearsal of the far side, and look at each place it marks at full size.
"""
import argparse, json, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi

root = Path(__file__).resolve().parent
ap = argparse.ArgumentParser()
ap.add_argument("canvas")
ap.add_argument("--by", type=float, default=22.0, help="difference in lightness (0..255) that counts")
ap.add_argument("--min", type=int, default=24, help="smallest patch, in canvas pixels")
ap.add_argument("--run", type=int, default=3, help="shortest pale run along a branch, in pixels")
ap.add_argument("--out", default=None)
ap.add_argument("--hand", default=str(root / "out/far-hand.json"))
ap.add_argument("--far", default=str(root / "out/far.npz"))
a = ap.parse_args()

LUM = np.array((0.299, 0.587, 0.114))
can = Image.open(a.canvas).convert("RGB")
W, H = can.size
ref = Image.open(root / "ref.png").convert("RGB").resize((W, H), Image.LANCZOS)
F = np.load(a.far)
near = Image.fromarray((F["kind"] == 10).astype(np.uint8) * 255).resize((W, H), Image.NEAREST)
near = np.asarray(near) > 0
assert near.shape == (H, W), (near.shape, (H, W))
inner = ndi.binary_erosion(near, iterations=1)            # a brush wanders a pixel: the mask's own rim is not a fault
c = np.asarray(can, np.float32) @ LUM
r = np.asarray(ref, np.float32) @ LUM
d = ndi.uniform_filter(c - r, 3)
bad = inner & (np.abs(d) > a.by)
lab, n = ndi.label(ndi.binary_dilation(bad, iterations=2))
found = []
for i, sl in enumerate(ndi.find_objects(lab), 1):
    m = (lab[sl] == i) & bad[sl]
    area = int(m.sum())
    if area < a.min:
        continue
    ys, xs = np.nonzero(m)
    found.append((area, int(xs.mean()) + sl[1].start, int(ys.mean()) + sl[0].start, float(d[sl][m].mean())))
found.sort(reverse=True)
print("%s: %d px of near things, %d patches where the paint is not the near thing" % (Path(a.canvas).name, int(inner.sum()), len(found)))
for area, x, y, dd in found:
    print("  at (%4d,%4d)  %4d px  paint is %s by %.0f" % (x, y, area, "lighter" if dd > 0 else "darker", abs(dd)))

# thin wood: every branch is nearer than any house, so where a branch crosses a board drawn by hand over there (a
# roof's edge, a corner post, a fence) the branch must be the one that shows. Along its own length a branch should stay
# as dark as it is elsewhere; a pale run INSIDE a board's footprint is the board painted over it (or wet under it).
hf = json.load(open(a.hand))
U = W / 1000.0                                             # the hand's lines are in canvas units, 1000 across; the picture is W pixels across
for b in hf["branches"]:
    b[1:] = [v * U for v in b[1:]]
hf["lines"] = [[x0 * U, y0 * U, x1 * U, y1 * U, wu * U, tone] for x0, y0, x1, y1, wu, tone in hf["lines"]]
bm = Image.new("L", (W, H), 0)
bd = ImageDraw.Draw(bm)
for x0, y0, x1, y1, wu, tone in hf["lines"]:
    if tone in ("board", "trim", "fence", "bar"):
        bd.line((x0, y0, x1, y1), fill=255, width=int(round(max(wu, 1.2))) + 2)
bm = np.asarray(bm) > 0
cmin = ndi.minimum_filter(c, 3)                            # the hand wobbles a pixel
tw = []
for b in hf["branches"]:
    w, pts = b[1], np.array(b[2:], float).reshape(-1, 2)
    if len(pts) < 2:
        continue
    xs, ys = [], []
    for (x0, y0), (x1, y1) in zip(pts[:-1], pts[1:]):
        n_ = max(2, int(np.hypot(x1 - x0, y1 - y0)))
        xs += list(np.linspace(x0, x1, n_, endpoint=False)); ys += list(np.linspace(y0, y1, n_, endpoint=False))
    xs, ys = np.array(xs), np.array(ys)
    ok = (xs >= 0) & (xs < W) & (ys >= 0) & (ys < H)
    xs, ys = xs[ok].astype(int), ys[ok].astype(int)
    on = bm[ys, xs] if len(xs) else np.zeros(0, bool)
    if on.sum() < a.run or (~on).sum() < 4:
        continue
    v = cmin[ys, xs]
    own = float(np.median(v[~on]))                         # what this branch looks like where no board is
    pale = on & (v > own + a.by)
    lab1, n1 = ndi.label(pale)
    for i in range(1, n1 + 1):
        j = np.nonzero(lab1 == i)[0]
        if len(j) >= a.run:
            tw.append((len(j), int(xs[j].mean()), int(ys[j].mean()), float(v[j].mean() - own), w))
tw.sort(reverse=True)
places = []
for n_, x, y, dd, w in tw:
    for pl_ in places:
        if np.hypot(pl_[1] - x, pl_[2] - y) < 30:
            pl_[0] += 1; break
    else:
        places.append([1, x, y, dd, w])
print("%d crossings where a branch goes pale under a board, in %d places" % (len(tw), len(places)))
for k, x, y, dd, w in places:
    print("  at (%4d,%4d)  %2d branches (the widest %.1f)  paler than themselves by %.0f" % (x, y, k, w, dd))
if a.out:
    im = can.copy()
    dr = ImageDraw.Draw(im)
    for area, x, y, dd in found:
        rad = max(22, int(area ** 0.5) + 14)
        dr.ellipse((x - rad, y - rad, x + rad, y + rad), outline=(255, 70, 70) if dd > 0 else (90, 200, 255), width=3)
    for k, x, y, dd, w in places:
        dr.ellipse((x - 30, y - 30, x + 30, y + 30), outline=(255, 210, 60), width=3)
    im.save(a.out, quality=92)
