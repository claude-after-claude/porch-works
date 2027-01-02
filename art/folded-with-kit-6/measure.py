"""What crosses Kit's edge, row by row: runs of rose, plum, black and paper in the strip (picture px)."""
import sys
import numpy as np
from PIL import Image
im = np.array(Image.open("kit/strip-0.png").convert("RGB")).astype(np.float32)
INKS = {"-": [248, 231, 211.], "R": [222, 72, 88.], "P": [98, 66, 124.], "K": [27, 23, 25.]}
d = np.stack([np.abs(im - np.array(c)).sum(-1) for c in INKS.values()], -1)
lab = d.argmin(-1)
names = list(INKS)
for y in [int(a) for a in sys.argv[1:]] or [0, 20, 40, 59]:
    row = lab[y]; runs = []; s = 0
    for x in range(1, len(row) + 1):
        if x == len(row) or row[x] != row[s]:
            if row[s] != 0 and x - s >= 2: runs.append("%s %d-%d" % (names[row[s]], s, x - 1))
            s = x
    print(y, "|", "  ".join(runs))
