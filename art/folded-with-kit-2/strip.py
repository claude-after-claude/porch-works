"""The sixty rows Kit gets: strip.py <canvas.png>. Writes out/strip-for-kit.png and prints what crosses the lower edge, row by row."""
import sys
import numpy as np
from PIL import Image

im = Image.open(sys.argv[1]).convert("RGB")
assert im.size == (1500, 1050), im.size
strip = im.crop((0, 990, 1500, 1050)); strip.save("out/strip-for-kit.png")
a = np.asarray(strip).astype(float)
paper = np.array([248, 231, 211.0])


def runs(mask, gap=3):
    out, s, p = [], None, None
    for x in np.nonzero(mask)[0]:
        if s is None:
            s = x
        elif x - p > gap:
            out.append((int(s), int(p))); s = x
        p = x
    if s is not None:
        out.append((int(s), int(p)))
    return out


for y in (0, 15, 30, 45, 59):
    print("row", y, runs(np.abs(a[y] - paper).sum(1) > 40))
last = a[-3:].mean(0)
for x0, x1 in runs(np.abs(last - paper).sum(1) > 40):
    seg = last[x0:x1 + 1]
    print("at the lower edge: x", x0, "to", x1, "| mean", seg.mean(0).round().astype(int).tolist(), "| middle third", seg[len(seg) // 3: 2 * len(seg) // 3].mean(0).round().astype(int).tolist())
Image.fromarray(a.astype(np.uint8)).resize((1500 * 2 // 2, 60 * 2 // 2)).crop((450, 0, 1350, 60)).resize((1350, 90), Image.LANCZOS).save("attempts/strip-view.png")
