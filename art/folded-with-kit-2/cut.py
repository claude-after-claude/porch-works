"""Cut the tub and the duck out of their photographs (once): cut.py. Writes cut-tub.npz and cut-duck.npz and a view of each."""
import numpy as np, cv2
from PIL import Image

# the tub: GrabCut from a box, then only what is pale and not wood-coloured
im = np.array(Image.open("looking/tub8-full.jpg").convert("RGB"))
bgr = cv2.cvtColor(im, cv2.COLOR_RGB2BGR)
mask = np.zeros(im.shape[:2], np.uint8)
rect = (160, 318, 1012 - 160, 748 - 318)
bg, fg = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
cv2.grabCut(bgr, mask, rect, bg, fg, 6, cv2.GC_INIT_WITH_RECT)
m = ((mask == cv2.GC_FGD) | (mask == cv2.GC_PR_FGD)).astype(np.uint8)
hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV).astype(np.float32)
wood = (hsv[..., 1] > 95) & (hsv[..., 0] < 30)                     # saturated orange-brown: wall and floor
m[wood] = 0
m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
n, lab, stats, _ = cv2.connectedComponentsWithStats(m)
big = 1 + np.argmax(stats[1:, cv2.CC_STAT_AREA])
m = (lab == big).astype(np.uint8)
m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
m = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.5) > 0.5
ys, xs = np.nonzero(m); print("tub", xs.min(), xs.max(), ys.min(), ys.max(), int(m.sum()))
np.savez_compressed("cut-tub.npz", rgb=im, mask=m)
v = im.astype(np.float32); v[~m] = v[~m] * 0.25 + np.array([40, 90, 200]) * 0.75
Image.fromarray(v.astype(np.uint8)).save("attempts/cut-tub.jpg", quality=85)

# the duck: on white
d = np.array(Image.open("looking/duck-full.jpg").convert("RGB"))
hs = cv2.cvtColor(cv2.cvtColor(d, cv2.COLOR_RGB2BGR), cv2.COLOR_BGR2HSV)
dm = (hs[..., 1] > 70).astype(np.uint8)                             # yellow and red are saturated; the white is not
dm = cv2.morphologyEx(dm, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8))   # the eye's white and black
n, lab, stats, _ = cv2.connectedComponentsWithStats(dm)
dm = lab == (1 + np.argmax(stats[1:, cv2.CC_STAT_AREA]))
dm = cv2.erode(dm.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
ys, xs = np.nonzero(dm); print("duck", xs.min(), xs.max(), ys.min(), ys.max())
np.savez_compressed("cut-duck.npz", rgb=d, mask=dm)
v = d.astype(np.float32); v[~dm] = v[~dm] * 0.25 + np.array([40, 90, 200]) * 0.75
Image.fromarray(v.astype(np.uint8)).save("attempts/cut-duck.jpg", quality=85)
