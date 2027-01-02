#!/usr/bin/env python3
"""A sleeve, after Cézanne's right-hand card player (Courtauld): the same bent arm three ways, beside his.
   1. a tube round the arm (what "the other chair" had)   2. cloth: fatter, hanging, a point at the elbow
   3. cloth with folds: spokes from the inside of the bend, a line under the upper arm, a cuff
   uv run --no-project --with numpy --with scipy --with pillow python sleeve.py out.jpg"""
import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[2]))
import numpy as np
from PIL import Image
from sdf import *

sh, el, wr, fi = v3((0.30, 0, 1.30)), v3((0.13, 0.02, 0.93)), v3((-0.20, 0.0, 0.985)), v3((-0.31, 0, 1.0))
back = [capsule((0.40, 0.08, 1.27), 0.17, (0.47, 0.08, 0.72), 0.20)]


def inner(prev, joint, nxt):
    d1 = (prev - joint) / np.linalg.norm(prev - joint); d2 = (nxt - joint) / np.linalg.norm(nxt - joint); b = d1 + d2
    return b / np.linalg.norm(b)


def build(kind):
    V = Volume((-0.45, -0.3, 0.55), (0.75, 0.4, 1.6), 0.004)
    coat = Group("coat", k=0.014, kcut=0.02)
    coat.add(*back, k=0.03)
    if kind == 0:
        coat.add(capsule(sh, 0.062, el, 0.055), capsule(el, 0.055, wr, 0.042), k=0.0)
    else:
        b = inner(sh, el, wr)
        coat.add(*sleeve(sh, el, 0.060, 0.056, sag=0.035, loose=1.32), k=0.03)
        coat.add(capsule(el - b * 0.012, 0.070, el - b * 0.03, 0.058), k=0.02)                       # the point of the elbow pushes the cloth out
        coat.add(*sleeve(el, wr - (wr - el) * 0.12, 0.060, 0.050, sag=0.012, loose=1.25), k=0.025)
        coat.add(capsule(wr - (wr - el) * 0.16, 0.056, wr - (wr - el) * 0.10, 0.054), k=0.01)        # the cloth gathers before the cuff
        coat.cut(capsule(wr - (wr - el) * 0.2, 0.040, wr + (wr - el) * 0.3, 0.040))                  # the cuff's mouth
    if kind == 2:
        b = inner(sh, el, wr); ax = np.cross(sh - el, wr - el); ax = ax / np.linalg.norm(ax); ru, rf = 0.060 * 1.32 + 0.004, 0.058 * 1.25
        # the pocket inside the bend: one soft valley across it, where the cloth has nowhere to go
        g = el + b * 0.118
        coat.cut(capsule(g - ax * 0.10, 0.026, g + ax * 0.10, 0.026))
        # two broad folds standing either side of the pocket, and one running from the point of the elbow up the back of the arm
        coat.add(*fold(sh, el, ru, ru, 0.80, 1.3, 0.72, -1.3, r=0.022, ref=b, sink=0.42), k=0.03)
        coat.add(*fold(el, wr, rf, rf * 0.9, 0.24, 1.3, 0.30, -1.3, r=0.020, ref=b, sink=0.42), k=0.03)
        coat.add(*fold(sh, el, ru, ru, 0.98, 2.6, 0.45, 2.0, r=0.024, ref=b, sink=0.4), k=0.03)
        coat.add(*fold(sh, el, ru, ru, 0.98, -2.6, 0.45, -2.0, r=0.024, ref=b, sink=0.4), k=0.03)
    V.put(coat)
    V.put(Group("flesh", k=0.01).add(capsule(wr - (wr - el) * 0.1, 0.034, wr, 0.036), capsule(wr, 0.038, fi, 0.03)))
    V.put(Group("table", k=0).add(box((-0.3, 0, 0.895), (0.5, 0.4, 0.02))))
    return V


cam = Camera((0.05, -3.2, 1.3), (0.08, 0, 1.08), 4300, W=1000, H=800, PY=400)
light = area_light((-2.2, -1.2, 2.6), (0.4, 0, 0), (0, 0.4, 0), 2, 2, (0.8, 0.4, -0.5))
COL = {"coat": (214, 196, 150), "flesh": (220, 160, 130), "table": (190, 96, 50), "": (40, 38, 40)}
tiles = []
POST = len(sys.argv) > 2
for kind in (0, 1, 2):
    V = build(kind); R = render(cam, [V], res=0.8)
    lit = np.zeros(R.hit.shape, np.float32); lit[R.hit] = irradiance(R.p[R.hit], R.n[R.hit], light, [V])
    lit = lit / np.percentile(lit[R.hit], 99)
    amb = 0.5 + 0.5 * R.n[:, 2]
    tone = np.clip(0.10 + 0.10 * amb + 0.95 * lit, 0, 1) ** 0.9
    if POST:
        q = np.quantile(tone[R.hit & (R.name == 1)], [0.12, 0.3, 0.5, 0.7, 0.88]); tone = (np.searchsorted(q, tone) / 5.0) * 0.8 + 0.2
    img = np.zeros((R.hit.size, 3), np.float32)
    for i, nm in enumerate(R.names):
        m = (R.name == i) & R.hit if nm else ~R.hit
        img[m] = np.array(COL[nm.split(".")[0] if nm else ""]) * (tone[m, None] if nm else 1)
    tiles.append(Image.fromarray(np.clip(img, 0, 255).astype(np.uint8).reshape(*R.shape, 3)))
ref = Image.open("small/cez-right-arm.jpg"); ref = ref.resize((int(ref.width * tiles[0].height / ref.height), tiles[0].height))
sheet = Image.new("RGB", (sum(t.width for t in tiles) + ref.width + 30, tiles[0].height), (20, 20, 20)); x = 0
for t in tiles + [ref]:
    sheet.paste(t, (x, 0)); x += t.width + 10
sheet.save(sys.argv[1] if len(sys.argv) > 1 else "sleeve.jpg", quality=90)
