"""Lay the three folds one under the other: my head, Kit's middle, my end.
python3 unfold.py  ->  out/unfolded.png, out/unfolded-view.jpg (1400 tall), out/unfolded-post.jpg (2000 tall)"""
from pathlib import Path
from PIL import Image
here = Path(__file__).parent
parts = [Image.open(p).convert("RGB") for p in (here / "out/head.png", here / "kit/middle.png", here / "legs/out/end.png")]
for im in parts:
    assert im.width == 1500, im.size
w = Image.new("RGB", (1500, sum(im.height for im in parts)), (248, 231, 211))
y = 0
for im in parts:
    w.paste(im, (0, y)); y += im.height
w.save(here / "out/unfolded.png")
for name, side in (("unfolded-view.jpg", 1400), ("unfolded-post.jpg", 2000)):
    v = w.copy(); v.thumbnail((side, side)); v.save(here / "out" / name, quality=90)
print(w.size)
