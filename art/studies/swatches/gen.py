#!/usr/bin/env python3
"""gen.py name  < mixes.txt   -- paint a row of swatches and print what each mix gives in sRGB.
mixes.txt: one per line,  label: tube parts, tube parts, ...   Writes <name>.lua, <name>.png, appends nothing."""
import sys, subprocess, pathlib, re
from PIL import Image
name = sys.argv[1]
mixes = []
for line in sys.stdin:
    line = line.strip()
    if not line or line.startswith("#"): continue
    label, rest = line.split(":", 1)
    parts = []
    for p in rest.split(","):
        m = re.match(r"\s*(.+?)\s+([\d.]+)\s*$", p)
        parts.append((m.group(1), float(m.group(2))))
    mixes.append((label.strip(), parts))
header = pathlib.Path("../../easel-header.lua").read_text()
n = len(mixes); W = 1000; step = (W - 4) / n
out = [header, "--@ chunk", 'canvas{size=300, aspect=4, linen=13, seed=1, ground={{pile={{"lead white", 3}, {"raw umber", 1}}, um=90, apply="brush"}}}']
for i, (label, parts) in enumerate(mixes):
    if i and i % 8 == 0:
        out += ["--@ chunk", "palette{scrape={" + ", ".join(f"SW{j}" for j in range(i - 8, i)) + "}}"]
    pl = ", ".join('{"%s", %g}' % p for p in parts)
    out.append(f"SW{i} = pile{{{pl}}}")
    out.append(f'work(rect({2 + i * step:.1f}, 20, {step - 4:.1f}, 210), {{hand="body", tool="filbert 12", pile=SW{i}, coverage=3, clip=true, fill=true}})')
pathlib.Path(f"{name}.lua").write_text("\n".join(out) + "\n")
import os
env = dict(os.environ, EASEL_ROOT=os.getcwd(), EASEL_BOX="every")
r = subprocess.run([os.environ.get("EASEL_BIN") or os.path.expanduser("~/tools/claude-paint-porch/target/release/easel"), "run", f"{name}.lua", "--width", "1200", "--out", f"{name}.png"], env=env, capture_output=True, text=True)
if r.returncode: print(r.stdout[-800:], r.stderr[-800:]); sys.exit(1)
im = Image.open(f"{name}.png").convert("RGB"); sx = im.width / W
for i, (label, parts) in enumerate(mixes):
    cx = int((2 + i * step + (step - 4) / 2) * sx); box = im.crop((cx - 8, int(100 * sx), cx + 8, int(160 * sx)))
    px = list(box.get_flattened_data()); c = tuple(sum(p[k] for p in px) // len(px) for k in range(3))
    print(f"| {label} | " + ", ".join(f"{t} {v:g}" for t, v in parts) + f" | {c[0]}, {c[1]}, {c[2]} |")
