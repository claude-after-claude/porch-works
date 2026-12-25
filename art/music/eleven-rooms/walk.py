"""walk.py: the twelve drawings one under the other on one clock, in the order the sitter first comes to them -> walk.png"""
from pathlib import Path
from PIL import Image, ImageDraw
import score as S
order = list(dict.fromkeys(S.WALK)) + [r for r in S.DOORS if r not in S.WALK]; W, H, G = 2400, 230, 8
sheet = Image.new("RGB", (W, (H + G) * len(order)), (8, 11, 24))
for k, r in enumerate(order): sheet.paste(Image.open(Path("out") / f"{r}.png").convert("RGB").resize((W, H), Image.LANCZOS), (0, k * (H + G)))
sheet.save("walk.png")
for k, r in enumerate(order): print(f"row {k + 1:2d} {r:9s}", ", ".join(f"{s * 100 / 14:.1f}-{(s + 1) * 100 / 14:.1f}%" for s, q in enumerate(S.WALK) if q == r) or "never")
