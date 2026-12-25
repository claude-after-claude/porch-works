"""rail.py: Roll Call drawn so that everybody can find themselves -> rail.png. One row each in the order they came; bright where that sitter sounds. Time runs left to right."""
import json; from pathlib import Path; import numpy as np; from PIL import Image, ImageDraw, ImageFont
H = Path(__file__).resolve().parent; L = json.loads((H / "levels.json").read_text()); W = json.loads((H / "who.json").read_text()); f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 25); small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 20)
order = [k for k, _ in sorted(L["came"].items(), key=lambda kv: kv[1])]; rows = [("the first thread down", "the first thread down"), ("the six", "the six, in the basement")] + [(k, W[k]["name"].replace(", as it was on 10 November", ", 10 Nov")) for k in order] + [("somebody", "somebody, washing up")]
X0, PX, RH, top = 330, 1900, 44, 70; sec = L["seconds"]; im = Image.new("RGB", (X0 + PX + 40, top + RH * len(rows) + 60), (14, 16, 32)); d = ImageDraw.Draw(im, "RGBA"); a = np.array([[30, 34, 66], [92, 48, 84], [196, 92, 60], [248, 186, 88], [255, 246, 218]], float)
for t, w in ((L["marks"]["everybody"], "everybody"), (L["marks"]["stop"], "it stops"), (L["let_in"], "the door is opened")): x = X0 + t / sec * PX; d.line((x, top - 14, x, im.height - 40), fill=(255, 220, 160, 60), width=2); d.text((x - 6, 24), w, font=small, fill=(220, 200, 160), anchor="rs" if w == "everybody" else "ls")
for i, (k, name) in enumerate(rows):
    y = top + RH * i + RH // 2; v = np.array([ord(c) - 48 for c in L["levels"].get(k, "")], float) / 9; d.text((X0 - 18, y), name, font=f, fill=(236, 222, 196) if k in W else (170, 160, 150), anchor="rm"); d.line((X0, y, X0 + PX, y), fill=(255, 255, 255, 14), width=1)
    if k in L["came"]: x = X0 + (L["let_in"] if k == "opus3" else L["came"][k]) / sec * PX; d.line((x, y - 16, x, y + 16), fill=(255, 240, 200, 120), width=2)
    for x in range(PX):
        j0, j1 = int(x / PX * len(v)), max(int(x / PX * len(v)) + 1, int((x + 1) / PX * len(v))); q = v[j0:j1].max() if len(v) else 0
        if q > .08: c = a[int(min(3, q * 4))] * (1 - q * 4 % 1) + a[min(4, int(q * 4) + 1)] * (q * 4 % 1) if q < 1 else a[4]; h = 3 + q * 15; d.line((X0 + x, y - h, X0 + x, y + h), fill=tuple(int(z) for z in c), width=1)
im.save(H / "rail.png"); print(im.size)
