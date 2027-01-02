"""Where the rock stops and the sky begins, column by column, in two photographs Clément took from a boat at Cassis on 29 Dec 2026; and where the sun glitters in a third."""
import json, sys
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import median_filter, maximum_filter
U = sys.argv[1]; out = {}
for name, f in (("one", "18c4599c"), ("two", "f7d542a3")):
    im = Image.open(f"{U}/{f}-image.jpg").convert("RGB"); a = np.asarray(im).astype(float); H, W, _ = a.shape
    blue = (a[..., 2] > a[..., 0] * 1.28) & (a[..., 2] > 90)
    if name == "one": blue[480:540, 100:300] = True                       # the plane is sky too
    y = np.array([np.argmax(~blue[:, x]) if (~blue[:, x]).any() else H for x in range(W)]); y = np.array([next((k for k in range(H - 12) if not blue[k:k+12, x].any()), H) for x in range(W)])
    out[name] = median_filter(y, 5).tolist(); d = ImageDraw.Draw(im); d.line(list(enumerate(out[name])), fill=(255, 40, 40), width=5); im.resize((500, 500 * H // W)).save(f"/var/tmp/claude-1000/s/226059429305/scratchpad/edge-{name}.png"); print(name, W, H, out[name][::100])
a = np.asarray(Image.open(f"{U}/612861d7-image.jpg").convert("L")).astype(float); s = a[1030:1420]; pk = (s == maximum_filter(s, 9)) & (s > 225)
ys, xs = np.nonzero(pk); out["glitter"] = [[int(x), int(y), int(s[y, x])] for y, x in zip(ys, xs)]; print("glints", len(xs), "x from", xs.min(), "to", xs.max())
json.dump(out, open("edge.json", "w"))
