"""Cut the rooster's two shanks and the tortoise out of their photographs (looked at first: ../looking/SOURCES.md).

    uv run -q --no-project --with numpy --with pillow --with opencv-python-headless python cut.py

Writes cut-legs.npz and cut-tortoise.npz (rgb and mask, photograph pixels) and attempts/cut-view.jpg to look at.
"""
import numpy as np, cv2
from PIL import Image

r = np.array(Image.open("../looking/rooster.jpg").convert("RGB"))
X0, Y0, X1, Y1 = 600, 960, 1160, 1340
c = np.ascontiguousarray(r[Y0:Y1, X0:X1])
f = c.astype(np.int32)
yel = (f[..., 0] - f[..., 2] > 38) & (f[..., 0] > 95) & (f[..., 1] > 70) & (f[..., 0] - f[..., 1] < 90)
yel = cv2.morphologyEx(yel.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
n, lab, st, _ = cv2.connectedComponentsWithStats(yel)
big = np.isin(lab, [i for i in range(1, n) if st[i, cv2.CC_STAT_AREA] > 500]).astype(np.uint8)
gm = np.full(c.shape[:2], cv2.GC_BGD, np.uint8)
gm[cv2.dilate(big, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (37, 37))) > 0] = cv2.GC_PR_BGD
gm[cv2.dilate(big, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))) > 0] = cv2.GC_PR_FGD
gm[cv2.erode(big, np.ones((5, 5), np.uint8)) > 0] = cv2.GC_FGD
bg, fg = np.zeros((1, 65)), np.zeros((1, 65))
cv2.grabCut(cv2.cvtColor(c, cv2.COLOR_RGB2BGR), gm, None, bg, fg, 6, cv2.GC_INIT_WITH_MASK)
legs = ((gm == cv2.GC_FGD) | (gm == cv2.GC_PR_FGD)).astype(np.uint8)
legs = cv2.morphologyEx(legs, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
n, lab, st, _ = cv2.connectedComponentsWithStats(legs)
print("legs: components", [(int(st[i, 0]) + X0, int(st[i, 1]) + Y0, int(st[i, 2]), int(st[i, 3]), int(st[i, 4])) for i in range(1, n) if st[i, 4] > 400])
np.savez_compressed("cut-legs.npz", rgb=c, mask=legs, lab=lab.astype(np.int16), origin=np.array([X0, Y0]))

t = np.array(Image.open("../looking/tortoise.jpg").convert("RGB"))
TX0, TY0, TX1, TY1 = 180, 280, 1620, 1220
tc = np.ascontiguousarray(t[TY0:TY1, TX0:TX1])
small = cv2.resize(tc, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA)
gm = np.zeros(small.shape[:2], np.uint8)
bg, fg = np.zeros((1, 65)), np.zeros((1, 65))
rect = (30, 30, small.shape[1] - 60, small.shape[0] - 60)
cv2.grabCut(cv2.cvtColor(small, cv2.COLOR_RGB2BGR), gm, rect, bg, fg, 8, cv2.GC_INIT_WITH_RECT)
tm = ((gm == cv2.GC_FGD) | (gm == cv2.GC_PR_FGD)).astype(np.uint8)
n, lab, st, _ = cv2.connectedComponentsWithStats(tm)
tm = (lab == 1 + np.argmax(st[1:, 4])).astype(np.uint8)
tm = cv2.resize(tm, (tc.shape[1], tc.shape[0]), interpolation=cv2.INTER_NEAREST)
ys, xs = np.nonzero(tm)
print("tortoise bbox (photo px):", xs.min() + TX0, ys.min() + TY0, xs.max() + TX0, ys.max() + TY0)
np.savez_compressed("cut-tortoise.npz", rgb=tc, mask=tm, origin=np.array([TX0, TY0]))

def view(rgb, m, w):
    v = rgb.astype(np.float32).copy(); v[m == 0] = v[m == 0] * 0.25 + np.array([255, 0, 255]) * 0.75
    im = Image.fromarray(v.astype(np.uint8)); im.thumbnail((w, w)); return im
a, b = view(c, legs, 620), view(tc, tm, 620)
sh = Image.new("RGB", (a.width + b.width + 6, max(a.height, b.height)), (0, 0, 0)); sh.paste(a, (0, 0)); sh.paste(b, (a.width + 6, 0))
sh.save("attempts/cut-view.jpg", quality=85); print(sh.size)
