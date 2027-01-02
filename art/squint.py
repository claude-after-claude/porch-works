#!/usr/bin/env python3
"""squint.py <picture> [--at x,y ...] [--blur N]

For painting from a photograph or copying a picture. With no --at: writes, next to the picture,
  <name>-1000.jpg   the picture 1000 units wide (canvas units, so positions read off it are positions on the canvas)
  <name>-squint.jpg the same blurred, as a painter squints: what is left is the tone masses
  <name>-masses.png the squint reduced to eight tones, and prints each tone with the share of the picture it covers
  <name>-grid.jpg   the picture with a 100-unit grid and its numbers, to read positions from by eye
With --at: prints the colour at each point (canvas units), blurred a little. Measure; what a thing looks like is
lighter than what is there.
"""
import sys, pathlib
from collections import Counter
from PIL import Image, ImageFilter, ImageDraw
args = sys.argv[1:]
if not args or args[0] in ("-h", "--help"): print(__doc__); sys.exit(0)
src = pathlib.Path(args[0]); stem = src.with_suffix("")
blur = float(args[args.index("--blur") + 1]) if "--blur" in args else None
im = Image.open(src).convert("RGB"); W = 1000; H = round(W * im.size[1] / im.size[0]); im = im.resize((W, H), Image.LANCZOS)
if "--at" in args:
    b = im.filter(ImageFilter.GaussianBlur(blur if blur is not None else 3)); px = b.load()
    for a in args[args.index("--at") + 1:]:
        if a.startswith("--"): break
        x, y = (int(float(v)) for v in a.split(",")); print(f"{x:5d},{y:5d}  {px[min(x, W - 1), min(y, H - 1)]}")
    sys.exit(0)
im.save(f"{stem}-1000.jpg", quality=90)
sq = im.filter(ImageFilter.GaussianBlur(blur if blur is not None else 14)); sq.save(f"{stem}-squint.jpg", quality=88)
q = sq.quantize(8, method=Image.Quantize.MEDIANCUT).convert("RGB"); q.save(f"{stem}-masses.png")
g = im.copy(); d = ImageDraw.Draw(g)
for x in range(0, W, 100): d.line([(x, 0), (x, H)], fill=(255, 0, 255)); d.text((x + 3, 3), str(x), fill=(255, 0, 255))
for y in range(0, H, 100): d.line([(0, y), (W, y)], fill=(255, 0, 255)); d.text((3, y + 3), str(y), fill=(255, 0, 255))
g.save(f"{stem}-grid.jpg", quality=88)
print(f"canvas 1000 x {H} (aspect {W}/{H})")
for col, n in Counter(q.get_flattened_data() if hasattr(q, "get_flattened_data") else q.getdata()).most_common(): print(col, f"{100 * n / (W * H):.0f}%")
