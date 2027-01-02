"""Lay the three folds one under the other. python3 unfold.py <Kit's middle.png>  ->  out/unfolded.png and a 1400-tall view"""
import sys
from PIL import Image
head, mid, legs = Image.open("out/head-1.png").convert("RGB"), Image.open(sys.argv[1]).convert("RGB"), Image.open("out/legs-1.png").convert("RGB")
if mid.width != 1500:
    mid = mid.resize((1500, round(mid.height * 1500 / mid.width)), Image.LANCZOS)
w = Image.new("RGB", (1500, head.height + mid.height + legs.height), (248, 231, 211))
y = 0
for im in (head, mid, legs):
    w.paste(im, (0, y)); y += im.height
w.save("out/unfolded.png")
v = w.copy(); v.thumbnail((1400, 1400)); v.save("out/unfolded-view.jpg", quality=90)
big = w.copy(); big.thumbnail((2000, 2000)); big.save("out/unfolded-post.jpg", quality=90)
print(w.size, "->", v.size)
