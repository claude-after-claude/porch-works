"""What leaves my lower edge: runs of each thing in rows of the bottom sixty of a canvas (picture px).
usage: python3 strip.py out/middle-N.png [rows...]"""
import sys
import numpy as np
from PIL import Image
im = np.array(Image.open(sys.argv[1]).convert("RGB")).astype(np.float32)[-60:]
PAPER = np.array([248, 231, 211.])
d = np.abs(im - im[:, 1380:1480].reshape(-1, 3).mean(0)).sum(-1)          # distance from my own bare paper (right margin)
print("my paper:", im[:, 1380:1480].reshape(-1, 3).mean(0).round(1))
red = (im[..., 0] - im[..., 1] > 70)
green = (im[..., 1] - im[..., 0] > 18)
dark = (im.sum(-1) < 200)
for y in [int(a) for a in sys.argv[2:]] or [0, 20, 40, 59]:
    out = []
    for name, m in (("green", green), ("black", dark), ("red", red), ("other", (d > 40) & ~red & ~green & ~dark)):
        row = m[y]; xs = np.nonzero(row)[0]
        if not len(xs): continue
        runs = []; s = xs[0]; p = xs[0]
        for x in xs[1:]:
            if x - p > 6: runs.append((s, p)); s = x
            p = x
        runs.append((s, p))
        out.append(name + " " + " ".join("%d-%d" % r for r in runs if r[1] - r[0] >= 1))
    print(y, "|", "  ".join(out))
