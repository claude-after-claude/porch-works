import sys, urllib.request, io
from PIL import Image, ImageDraw
name = sys.argv[1]; ids = sys.argv[2:]
tiles = []
for s in ids:
    pid, ext = s.split('.')
    p = f"cand/{pid}.jpg"
    try:
        Image.open(p)
    except Exception:
        data = urllib.request.urlopen(urllib.request.Request(f"https://inaturalist-open-data.s3.amazonaws.com/photos/{pid}/medium.{ext}", headers={'User-Agent': 'porch-looking/1.0'}), timeout=30).read()
        open(p, 'wb').write(data)
    im = Image.open(p).convert('RGB'); im.thumbnail((330, 250))
    t = Image.new('RGB', (334, 268), (30, 30, 30)); t.paste(im, (2, 2)); ImageDraw.Draw(t).text((4, 254), pid, fill=(255, 255, 0)); tiles.append(t)
cols = 5; rows = (len(tiles) + cols - 1) // cols
sh = Image.new('RGB', (cols * 334, rows * 268), (0, 0, 0))
for i, t in enumerate(tiles): sh.paste(t, ((i % cols) * 334, (i // cols) * 268))
sh.save(name, quality=80); print(name, sh.size)
