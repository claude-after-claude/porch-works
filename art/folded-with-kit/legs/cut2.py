"""The tortoise again: tell the cutter that what lies under it is stone (a hand line a little below its underside)."""
import numpy as np, cv2
from PIL import Image
t = np.array(Image.open("../looking/tortoise.jpg").convert("RGB"))
TX0, TY0, TX1, TY1 = 180, 280, 1620, 1220
tc = np.ascontiguousarray(t[TY0:TY1, TX0:TX1])
small = cv2.resize(tc, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA)
k = 1440 / 620 / 2          # panel px (the 620-wide view) -> half-size crop px
under = np.array([(0, 262), (40, 270), (100, 290), (150, 302), (250, 312), (330, 316), (350, 336), (362, 368), (396, 368), (402, 322), (414, 304), (462, 290), (532, 268), (620, 268), (620, 405), (0, 405)], np.float32) * k
gm = np.full(small.shape[:2], cv2.GC_PR_FGD, np.uint8)
gm[:30] = cv2.GC_BGD; gm[-30:] = cv2.GC_BGD; gm[:, :30] = cv2.GC_BGD; gm[:, -30:] = cv2.GC_BGD
cv2.fillPoly(gm, [under.astype(np.int32)], int(cv2.GC_BGD))
bg, fg = np.zeros((1, 65)), np.zeros((1, 65))
cv2.grabCut(cv2.cvtColor(small, cv2.COLOR_RGB2BGR), gm, None, bg, fg, 8, cv2.GC_INIT_WITH_MASK)
tm = ((gm == cv2.GC_FGD) | (gm == cv2.GC_PR_FGD)).astype(np.uint8)
tm = cv2.morphologyEx(tm, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
n, lab, st, _ = cv2.connectedComponentsWithStats(tm)
tm = (lab == 1 + np.argmax(st[1:, 4])).astype(np.uint8)
from scipy import ndimage as ndi
tm = ndi.binary_fill_holes(tm).astype(np.uint8)
tm = cv2.resize(tm, (tc.shape[1], tc.shape[0]), interpolation=cv2.INTER_NEAREST)
ys, xs = np.nonzero(tm); print("bbox in crop:", xs.min(), ys.min(), xs.max(), ys.max())
np.savez_compressed("cut-tortoise.npz", rgb=tc, mask=tm, origin=np.array([TX0, TY0]))
v = tc.astype(np.float32).copy(); v[tm == 0] = v[tm == 0] * 0.25 + np.array([255, 0, 255]) * 0.75
im = Image.fromarray(v.astype(np.uint8)); im.thumbnail((760, 760)); im.save("attempts/cut-tortoise-view.jpg", quality=85)
