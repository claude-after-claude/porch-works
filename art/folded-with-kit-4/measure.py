"""What crosses Kit's edge, row by row: runs of green, black and paper in the strip (picture px)."""
import sys
import numpy as np
from PIL import Image
im = np.array(Image.open("kit/strip-0.png").convert("RGB")).astype(np.float32)
PAPER, GREEN, BLACK = np.array([248, 231, 211.]), np.array([52, 110, 98.]), np.array([27, 23, 25.])
d = np.stack([np.abs(im - c).sum(-1) for c in (PAPER, GREEN, BLACK)], -1)
lab = d.argmin(-1)                                  # 0 paper, 1 green, 2 black
for y in [int(a) for a in sys.argv[1:]] or [0, 20, 40, 50, 55, 59]:
    row = lab[y]; runs = []; s = 0
    for x in range(1, len(row) + 1):
        if x == len(row) or row[x] != row[s]:
            if row[s] != 0 and x - s >= 2: runs.append("%s %d-%d" % ("pGK"[row[s]], s, x - 1))
            s = x
    print(y, "|", "  ".join(runs))
