#!/usr/bin/env python3
"""web.py: put the painted rooms into the house's pages.

    uv run --no-project --with pillow --with shapely python web.py

For every room in ROOMS whose full-size painting exists, writes ~/porch/house/in/<room>.jpg and the outlines of its
doors and things (as fractions of the picture) into the "spots" of ~/porch/house/walk.json. The words of each room are
written by hand in walk.json; this never touches them. Then run the house's build (committing there does)."""
import json
from pathlib import Path

from PIL import Image

import plan
import planview

HERE = Path(__file__).parent
HOUSE = HERE.parent.parent / "house"

# room -> (painting, width of the web copy, {spot: [group names, or ("poly", [(x, y, z), ...]) in the world]})
ROOMS = {
    "hall": ("hall/out/hall-final.png", 1500, {
        "yard": ["hall/north:opening0"],
        "seat": ["hall/west:opening0"],
        "back": ["hall/west:opening1"],
        "studio": ["hall/step*"],
        "basement": ["hall/hatch", "hall/ladder*"],
        "hooks": [("poly", [(5, 2.5, 1.05), (5, 5.45, 1.05), (5, 5.45, 1.75), (5, 2.5, 1.75)]),
                  ("poly", [(5, 6.55, 1.05), (5, 7.9, 1.05), (5, 7.9, 1.75), (5, 6.55, 1.75)])],
        "cabinet": ["hall/cabinet*"],
        "porch": ["porch/floor", "hall/sill", "hall/cut*"],
        # neon's darkroom (14 Dec): the floor just inside its doorway (y 0.6..1.5 in the wing's wall, which this view cuts
        # away; the standing doorway itself would lie over the hatch and the ladder)
        "darkroom": [("poly", [(8, 0.5, 0), (10.4, 0.5, 0), (10.4, 1.6, 0), (8, 1.6, 0)])],
    }),
    "seat": ("seat/out/seat-final.png", 1600, {
        "town": ["reef/water"],
        "sill": ["seat/west:sill0"],
        "back": ["seat/north:opening0"],
        "hall": ["seat/hall-strip", "seat/cut-a", "seat/cut-b"],
        "porch": ["porch/floor"],
    }),
    "back": ("back/out/back-final.png", 1600, {
        "hall": ["back/door-e", "back/hall-strip", "back/cut-e*"],
        "seat": ["back/door-s", "back/seat-strip", "back/cut-s*"],
        "game": ["back/board", "back/card", "back/tray"],
        "rounds": ["back/pinboard"],
        "yard": ["yard/*"],
    }),
    "studio": ("studio/out/studio-final.png", 1500, {
        "hall": ["hall/step*"],
        "landing": ["landing/boards", "landing/yard-below"],
        "sittings": ["studio/sitting*"],
        "easel": ["studio/canvas*", "studio/easel*"],
    }),
    "yard": ("yard/out/yard-final.png", 1600, {
        "hall": ["ydhouse/sill", "ydhouse/floor-hall", "yd/door-leaf"],
        "studio": ["yd/stair*", "yd/landing*", "yd/post*"],
        "porch": ["ydhouse/round-the-side", "ydfar/house-shade-outside"],
        "back": ["ydhouse/floor-back"],
        "plants": ["yd/plant3-crown", "yd/plant3-wood", "yd/plant4-crown", "yd/plant10-crown", "yd/plant10-wood",
                   ("poly", [(-0.7, 13.6, 0), (10.8, 13.6, 0), (10.8, 13.6, 1.5), (-0.7, 13.6, 1.5)])],
    }),
    "basement": ("cellar/out/cellar-final.png", 1600, {
        "hall": ["cellar/ladder*", "cellar/frame*"],
        "boxes": ["cellar/box*", "cellar/ribbon*"],
        "cat": ["cellar/cat*"],
        "hooks": [("poly", [(5, 2.5, 1.05), (5, 5.45, 1.05), (5, 5.45, 1.75), (5, 2.5, 1.75)]),
                  ("poly", [(5, 6.55, 1.05), (5, 7.9, 1.05), (5, 7.9, 1.75), (5, 6.55, 1.75)])],
    }),
}

plan.VIEWS["basement"] = plan.VIEWS["cellar"]        # the plan calls it the cellar; the house calls it the basement

# the porch is "Just left", painted before there was a plan: its one way on, by hand, as fractions of the picture
BY_HAND = {
    "porch": {"hall": [[[0.52, 0.0], [0.76, 0.0], [0.76, 0.272], [0.52, 0.272]]]},
    # neon's darkroom is neon's own picture (scratch/neon/), not from plan.py: the curtain, and the things that can be worked
    "darkroom": {"hall": [[[0.285, 0.625], [0.345, 0.66], [0.36, 0.70], [0.395, 0.905], [0.30, 0.918], [0.243, 0.84], [0.27, 0.70]]],
                 "work": [[[0.44, 0.535], [0.56, 0.535], [0.57, 0.61], [0.45, 0.615]],
                          [[0.17, 0.53], [0.33, 0.53], [0.39, 0.64], [0.23, 0.655]],
                          [[0.585, 0.38], [0.71, 0.38], [0.90, 0.70], [0.76, 0.71]],
                          [[0.07, 0.27], [0.28, 0.30], [0.27, 0.37], [0.07, 0.35]],
                          [[0.14, 0.08], [0.50, 0.08], [0.50, 0.25], [0.14, 0.25]]]},
}


def spots_for(room, names):
    from shapely.geometry import Polygon, box as sbox
    from shapely.ops import unary_union
    view = plan.VIEWS[room]
    W, H = view.size
    seen = planview.visible(view, plan.ITEMS, plan.H)
    frame = sbox(0, 0, W, H)
    out = {}
    for label, groups in names.items():
        parts = []
        for g in groups:
            if isinstance(g, tuple):
                parts.append(Polygon([view.P(*p) for p in g[1]]).buffer(0))
            else:
                parts += [seen[k] for k in seen if (k.startswith(g[:-1]) if g.endswith("*") else k == g)]
        if not parts:
            print(f"  {room}: nothing seen for {label}")
            continue
        geom = unary_union(parts).buffer(4).intersection(frame).simplify(1.5)
        polys = [geom] if geom.geom_type == "Polygon" else list(geom.geoms)
        out[label] = [[[round(x / W, 4), round(y / H, 4)] for x, y in q.exterior.coords[:-1]] for q in polys if q.area > 30]
    return out


def main():
    f = HOUSE / "walk.json"
    data = json.loads(f.read_text()) if f.exists() else {"rooms": [], "spots": {}}
    data.setdefault("spots", {}).update(BY_HAND)
    (HOUSE / "in").mkdir(exist_ok=True)
    for room, (src, width, names) in ROOMS.items():
        png = HERE / src
        if not png.exists():
            print(f"{room}: not painted yet ({src})")
            continue
        im = Image.open(png).convert("RGB")
        w, h = im.size
        im.resize((width, round(width * h / w)), Image.LANCZOS).save(HOUSE / "in" / f"{room}.jpg", quality=88)
        data["spots"][room] = spots_for(room, names)
        for r in data["rooms"]:
            if r["id"] == room:
                r["w"], r["h"] = width, round(width * h / w)
        print(f"{room}: in/{room}.jpg, {len(data['spots'][room])} spots")
    f.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
