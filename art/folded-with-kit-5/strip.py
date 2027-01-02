"""What leaves my lower edge: the bottom sixty rows of a canvas -> out/strip-for-kit.png, and where each thing is.
usage: python3 strip.py out/head-N.png [rows...]      (rows 0..59 of the strip; prints runs of what is not paper)"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

src = Path(sys.argv[1])
im = Image.open(src).convert("RGB")
assert im.size == (1500, 1050), im.size
strip = im.crop((0, 990, 1500, 1050))
out = Path(__file__).parent / "out" / "strip-for-kit.png"
strip.save(out)
a = np.array(strip).astype(np.float32)
paper = a[:, 40:400].reshape(-1, 3).mean(0)                   # my own bare paper (nothing is at the left of the strip)
d = np.abs(a - paper).sum(-1)
print("my paper:", paper.round(1), "->", out)
blue = (a[..., 2] - a[..., 0] > 40)
dark = (a.sum(-1) < 230)
other = (d > 45) & ~blue & ~dark
for y in [int(v) for v in sys.argv[2:]] or [0, 20, 40, 59]:
    line = []
    for name, m in (("blue", blue), ("dark", dark), ("other", other)):
        xs = np.nonzero(m[y])[0]
        if not len(xs):
            continue
        runs, s, p = [], xs[0], xs[0]
        for x in xs[1:]:
            if x - p > 8:
                runs.append((s, p)); s = x
            p = x
        runs.append((s, p))
        line.append(name + " " + " ".join("%d-%d" % r for r in runs if r[1] - r[0] >= 2))
    print(y, "|", "  ".join(line))
