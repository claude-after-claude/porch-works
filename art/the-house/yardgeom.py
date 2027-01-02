"""The yard's things, for plan.py.

What grows in the yard is not designed here. `yard/plants.json` is what the yard page's own script drew on the morning
of 12 December 2026 (`node yard/plants.js`): eleven plants, one per stretch nobody witnessed, and the fence's boards.
This stands them in the world, gives the woody ones some depth, and works out the shadows: of the house (the low part
and the tall wing, both behind us), of the tree on the ground and on the two fences, of the stair.

    add(plan)         puts the yard's items into the plan
    write_lua(view)   writes yard/chunks/00c-plants.lua: every stem, leaf, twig and board in canvas units, with whether
                      the sun has it
"""
import json
import math
import random
import re
from pathlib import Path

from shapely.geometry import LineString, Point, Polygon, box as sbox
from shapely.ops import split, unary_union

HERE = Path(__file__).parent
S = 0.0121            # metres per page unit (the page's fence is about 140 units: 1.7 m)
KX = 0.0145           # the page's width (1000 units) spread over the yard's 14.5 m
X0 = -1.6             # the west fence
YN = 16.0             # the north fence
YH = 8.14             # the house's back wall, outside face
YW0 = 9.4             # the west fence starts here: south of it is the way round to the porch
PY0 = 444.0           # the page's ground line
SX, SY = 1.5, 0.8     # the sun: a point at height z throws its shadow 1.5 z west and 0.8 z north
LOW, TALL = 2.6, 5.6  # the house's two heights: the rooms, and the wing with the studio on top


def shaded_by_house(x, y, z):
    """Does the house (behind us) stand between this point and the sun?"""
    t = (y - YH) / SY                       # the ray toward the sun reaches the back wall's plane here
    if t < 0:
        return True
    xw, zw = x + SX * t, z + t
    if 0 <= xw <= 8 and zw <= LOW:
        return True
    if 8 <= xw <= 12.5 and zw <= TALL:
        return True
    t2 = (8 - x) / SX                       # ... or the wing's west wall, over the low roof
    return t2 > t and y - SY * t2 > -4 and z + t2 <= TALL


def house_shade():
    """The house's shadow on the yard's ground (a shapely polygon in world x, y)."""
    def hull(x0, y0, x1, y1, h):
        base = sbox(x0, y0, x1, y1)
        top = sbox(x0 - SX * h, y0 + SY * h, x1 - SX * h, y1 + SY * h)
        return unary_union([base, top]).convex_hull
    return unary_union([hull(0, 0, 8, YH, LOW), hull(8, -4, 12.5, YH, TALL)])


def pieces(geom):
    """A geometry as polygons without holes (a hole is opened by cutting across it)."""
    out = []
    todo = [geom] if geom.geom_type == "Polygon" else [g for g in getattr(geom, "geoms", []) if g.geom_type == "Polygon"]
    while todo:
        p = todo.pop()
        if p.area < 1e-5:
            continue
        if not p.interiors:
            out.append(p)
            continue
        c = Polygon(p.interiors[0]).representative_point()
        x0, _, x1, _ = p.bounds
        for part in split(p, LineString([(x0 - 1, c.y), (x1 + 1, c.y)])).geoms:
            todo.append(part)
    return out


# ---------------------------------------------------------------- the plants, read from the page
def read_plants():
    d = json.loads((HERE / "yard" / "plants.json").read_text())
    plants = []
    for i, p in enumerate(d["plants"]):
        seed = int(p["start"] // 86400000)
        rnd = random.Random(seed)
        bx, by = X0 + p["x"] * KX, 12.95 + 1.6 * rnd.random()
        svg = p["svg"]
        loc = lambda px, py: ((px - p["x"]) * S, (PY0 - py) * S)       # page point -> (across, up) in metres from the foot
        el = {"i": i, "days": p["days"], "x": bx, "y": by, "stems": [], "leaves": [], "heads": [], "twigs": [], "blobs": [], "kind": None}
        for m in re.finditer(r'<path d="M([\d.-]+) ([\d.-]+) q([\d.-]+) ([\d.-]+) ([\d.-]+) ([\d.-]+)"[^>]*stroke="(#\w+)" stroke-width="([\d.]+)"', svg):
            x, y, cx, cy, dx, dy = map(float, m.groups()[:6])
            pts = []
            for k in range(7):
                t = k / 6
                qx = (1 - t) ** 2 * x + 2 * (1 - t) * t * (x + cx) + t * t * (x + dx)
                qy = (1 - t) ** 2 * y + 2 * (1 - t) * t * (y + cy) + t * t * (y + dy)
                pts.append(loc(qx, qy))
            el["stems"].append({"pts": pts, "w": float(m.group(8)) * S, "straw": m.group(7) == "#b9a36a"})
        for m in re.finditer(r'<ellipse cx="([\d.-]+)" cy="([\d.-]+)" rx="([\d.]+)" ry="([\d.]+)"[^>]*rotate\(([\d.-]+) ([\d.-]+) ([\d.-]+)\)', svg):
            cx, cy, rx, ry, a, ox, oy = map(float, m.groups())
            ar = math.radians(a)
            ex = ox + (cx - ox) * math.cos(ar) - (cy - oy) * math.sin(ar)
            ey = oy + (cx - ox) * math.sin(ar) + (cy - oy) * math.cos(ar)
            lx, lz = loc(ex, ey)
            el["leaves"].append({"c": (lx, lz), "rx": rx * S, "ry": ry * S, "rot": -ar})      # the page's y runs down
        circles = [tuple(map(float, m.groups()[:3])) + (m.group(4),) for m in re.finditer(r'<circle cx="([\d.-]+)" cy="([\d.-]+)" r="([\d.]+)" fill="(#\w+)"', svg)]
        lines = [tuple(map(float, m.groups())) for m in re.finditer(r'<line x1="([\d.-]+)" y1="([\d.-]+)" x2="([\d.-]+)" y2="([\d.-]+)" stroke="#\w+" stroke-width="([\d.]+)"', svg)]
        if lines:
            # a woody thing. The page draws it flat; here each branch also goes a little toward us or away, so that it
            # has a depth to throw a shadow from. The first length of trunk goes straight up.
            off = {}
            for k, (x1, y1, x2, y2, w) in enumerate(lines):
                a, b = (round(x1, 1), round(y1, 1)), (round(x2, 1), round(y2, 1))
                if k == 0:
                    off[a] = 0.0
                    off[b] = 0.0
                else:
                    off[b] = off.get(a, 0.0) + rnd.uniform(-1, 1) * 0.6 * math.hypot(x2 - x1, y2 - y1) * S
                (ax, az), (bx_, bz) = loc(x1, y1), loc(x2, y2)
                el["twigs"].append({"a": (ax, off[a], az), "b": (bx_, off[b], bz), "w": w * S})
            ends = {}
            for t in el["twigs"]:
                ends[(round(t["b"][0], 4), round(t["b"][2], 4))] = t
            for cx, cy, r, _ in circles:
                lx, lz = loc(cx, cy)
                el["blobs"].append({"c": (lx, off.get((round(cx, 1), round(cy, 1)), 0.0), lz), "r": r * S, "tip": True})
                # the page puts one leaf at each twig's end. Paint wants a crown, not a string of beads: a smaller
                # one halfway back along the same twig
                t = ends.get((round(lx, 4), round(lz, 4)))
                if t:
                    el["blobs"].append({"c": tuple((u + v) / 2 for u, v in zip(t["a"], t["b"])), "r": r * S * 0.8, "tip": False})
            el["kind"] = "tree" if p["days"] >= 40 else "shrub"
        else:
            for cx, cy, r, _ in circles:
                lx, lz = loc(cx, cy)
                el["heads"].append({"c": (lx, lz), "r": r * S})
            el["kind"] = "straw" if el["stems"] and el["stems"][0]["straw"] else "weed" if el["leaves"] else "tuft"
        sun = (SX, -SY, 1.0)
        for b in el["blobs"]:
            b["sun"] = True
            for o in el["blobs"]:
                if o is b: continue
                dv = [o["c"][i] - b["c"][i] for i in range(3)]
                t = sum(dv[i] * sun[i] for i in range(3)) / sum(v * v for v in sun)
                if t <= 0.02: continue
                miss = math.sqrt(sum((dv[i] - t * sun[i]) ** 2 for i in range(3)))
                if miss < 0.45 * o["r"]:
                    b["sun"] = False
                    break
        plants.append(el)
    boards = [(X0 + x * KX, 42 * KX, (PY0 - 4 - top) * S) for x, top in d["boards"]]       # (x, width, height)
    return plants, boards


PLANTS, BOARDS_N = read_plants()
_r = random.Random(7)
BOARDS_W = [(YW0 + k * 0.61, 0.58, 1.58 + 0.17 * _r.random()) for k in range(11)]           # (y, width, height)
BOARDS_N = BOARDS_N + [(BOARDS_N[-1][0] + (k + 1) * 46 * KX, 42 * KX, 1.58 + 0.17 * _r.random()) for k in range(6)]


def leaf_poly(lf, n=8):
    """A weed's leaf (an ellipse in the plant's own plane) as points (across, up) from the plant's foot."""
    (cx, cz), rx, ry, rot = lf["c"], lf["rx"], lf["ry"], lf["rot"]
    return [(cx + rx * math.cos(t) * math.cos(rot) - ry * math.sin(t) * math.sin(rot), cz + rx * math.cos(t) * math.sin(rot) + ry * math.sin(t) * math.cos(rot))
            for t in [k * 2 * math.pi / n for k in range(n)]]


def world(pl, c):
    """A plant's local point (across, [depth,] up) in the world."""
    if len(c) == 2:
        return (pl["x"] + c[0], pl["y"], c[1])
    return (pl["x"] + c[0], pl["y"] + c[1], c[2])


def cast(p):
    """Where the sun puts a point's shadow, on a ground that goes on past the fences."""
    return (p[0] - SX * p[2], p[1] + SY * p[2])


def blob_shadow(c, r):
    gx, gy = cast(c)
    n = math.hypot(SX, SY)
    ux, uy = -SX / n, SY / n
    major = r * math.sqrt(1 + n * n)
    return Polygon([(gx + major * math.cos(t) * ux - r * math.sin(t) * uy, gy + major * math.cos(t) * uy + r * math.sin(t) * ux) for t in [k * math.pi / 8 for k in range(16)]])


def twig_shadow(a, b, w):
    return LineString([cast(a), cast(b)]).buffer(max(w, 0.012) / 2 * 1.3, cap_style=1)


def plant_shadow(pl, min_w=0.0):
    """A woody plant's whole shadow on the endless ground."""
    parts = [blob_shadow(world(pl, b["c"]), b["r"]) for b in pl["blobs"]]
    parts += [twig_shadow(world(pl, t["a"]), world(pl, t["b"]), t["w"]) for t in pl["twigs"] if t["w"] >= min_w]
    return unary_union(parts)


def on_surfaces(shadow, fence_n, fence_w):
    """Split a shadow on the endless ground into what lies on the yard's ground and what the two fences catch first.
    Returns (ground polygon in x, y; north-fence polygon in x, z; west-fence polygon in y, z)."""
    from shapely.affinity import affine_transform
    big = 60
    ground = shadow.intersection(sbox(X0, YH, big, YN))
    # past the north fence: a ray that would land at (gx, gy) crosses y = YN at height (gy - YN) / SY
    # past the west fence: it crosses x = X0 at height (X0 - gx) / SX. The higher crossing comes first.
    # the line where the two heights are equal runs from the corner (X0, YN) in the direction (-SX, SY)
    corner_far = (X0 - SX * big, YN + SY * big)
    reg_n = Polygon([(X0, YN), corner_far, (big, YN + SY * big), (big, YN)])
    reg_w = Polygon([(X0, YN), corner_far, (X0 - SX * big, YW0), (X0, YW0)])
    n = affine_transform(shadow.intersection(reg_n), [1, SX / SY, 0, 1 / SY, -SX / SY * YN, -YN / SY])      # (gx, gy) -> (gx + SX h, h)
    w = affine_transform(shadow.intersection(reg_w), [SY / SX, 1, -1 / SX, 0, -SY / SX * X0, X0 / SX])        # (gx, gy) -> (gy - SY h, h)
    return ground, n.intersection(fence_n), w.intersection(fence_w)


def fence_shapes():
    n = unary_union([sbox(x, 0, x + w + 0.03, h) for x, w, h in BOARDS_N])
    w = unary_union([sbox(y, 0, y + wd + 0.03, h) for y, wd, h in BOARDS_W])
    return n, w


DOOR_OPEN = math.radians(128)      # the back door, pushed wide and left: its outer face is turned toward us
DOOR_END = (6.2 - 0.9 * math.cos(DOOR_OPEN), YH + 0.9 * math.sin(DOOR_OPEN))


# ---------------------------------------------------------------- into the plan
C = dict(sun=(216, 212, 150), shade=(104, 116, 100), beyond=(232, 228, 186), out=(112, 120, 106), fn=(186, 146, 100), fw=(214, 176, 122),
         fn_sh=(120, 100, 80), fw_sh=(132, 110, 86), ground_sh=(128, 140, 104), wood=(86, 74, 60), crown=(78, 104, 64), shrub=(96, 120, 70),
         stair_top=(150, 128, 100), stair_sun=(214, 184, 134), stair_a=(84, 72, 62), stair_b=(120, 100, 80), leaf=(170, 140, 104), dark=(28, 26, 24))


def add(plan):
    poly, floor, box = plan.poly, plan.floor, plan.box
    ZS = plan.ZS
    # the land past the fence, and the ground outside the west fence (in the fence's own shadow)
    floor("ydfar", -30, YN, 60, 60, C["beyond"], name="beyond")
    floor("ydfar", -30, 0, X0, 60, C["beyond"], name="outside")
    poly("ydfar", "fence-shadow", [(X0, YW0, 0.001), (X0, YN, 0.001), (X0 - SX * 1.7, YN + SY * 1.7, 0.001), (X0 - SX * 1.7, YW0 + SY * 1.7, 0.001)], C["out"], "mark")
    hs_out = house_shade().intersection(sbox(-30, YH, X0, YN))
    for pc in pieces(hs_out):
        poly("ydfar", "house-shade-outside", [(x, y, 0.001) for x, y in pc.exterior.coords[:-1]], C["out"], "mark")
    # the ground: sun everywhere, then the house's shadow lying on it
    floor("yd", X0, YH, 60, YN, C["sun"], name="sun")
    hs = house_shade().intersection(sbox(X0, YH, 60, YN))
    for k, pc in enumerate(pieces(hs)):
        poly("yd", "house-shade", [(x, y, 0.001) for x, y in pc.exterior.coords[:-1]], C["shade"], "mark")
    # the fences: boards, none quite the same height. We see the north one's south face and the west one's east face.
    for x, w, h in BOARDS_N:
        plan.ITEMS.append(("yd", "fence-n", [(x, YN, 0), (x + w + 0.03, YN, 0), (x + w + 0.03, YN, h), (x, YN, h)], C["fn"], ("face", (0, -1))))
    for y, w, h in BOARDS_W:
        plan.ITEMS.append(("yd", "fence-w", [(X0, y, 0), (X0, y + w + 0.03, 0), (X0, y + w + 0.03, h), (X0, y, h)], C["fw"], ("face", (1, 0))))
    fence_n, fence_w = fence_shapes()
    # the woody things: the tree's trunk and limbs, its crown, the two shrubs; and what they throw
    for pl in PLANTS:
        if pl["kind"] not in ("tree", "shrub"):
            continue
        nm = f"plant{pl['i']}"
        for t in pl["twigs"]:
            if t["w"] < 0.04:
                continue                       # thinner than four centimetres: a stroke, painted over dry paint
            a, b = world(pl, t["a"]), world(pl, t["b"])
            dx, dz = b[0] - a[0], b[2] - a[2]
            n = math.hypot(dx, dz) or 1
            ox, oz = -dz / n * t["w"] / 2, dx / n * t["w"] / 2
            poly("yd", f"{nm}-wood", [(a[0] + ox, a[1], a[2] + oz), (b[0] + ox, b[1], b[2] + oz), (b[0] - ox, b[1], b[2] - oz), (a[0] - ox, a[1], a[2] - oz)], C["wood"])
        for bl in pl["blobs"]:
            cx, cy, cz = world(pl, bl["c"])
            r = bl["r"]
            poly("yd", f"{nm}-crown", [(cx + r * math.cos(k * math.pi / 5), cy, cz + r * math.sin(k * math.pi / 5)) for k in range(10)], C["crown"] if pl["kind"] == "tree" else C["shrub"])
        g, n, w = on_surfaces(plant_shadow(pl), fence_n, fence_w)
        g = g.difference(hs)
        for k, pc in enumerate(pieces(g)):
            poly("yd", f"{nm}-shadow", [(x, y, 0.002) for x, y in pc.exterior.coords[:-1]], C["ground_sh"], "shade")
        for k, pc in enumerate(pieces(n)):
            poly("yd", f"{nm}-on-n{k}", [(x, YN - 0.002, z) for x, z in pc.exterior.coords[:-1]], C["fn_sh"], ("decal", "fence-n"))
        for k, pc in enumerate(pieces(w)):
            poly("yd", f"{nm}-on-w{k}", [(X0 + 0.002, y, z) for y, z in pc.exterior.coords[:-1]], C["fw_sh"], ("decal", "fence-w"))
    # the studio's outside stair, down the wing's north wall toward the east, and its landing
    sun_line = lambda y: 12.5 - SX / SY * (y - YH)          # east of this line the wing's shadow has ended, at any height
    stair_shadow = []
    for k in range(12):
        x0, z = 10.1 + 0.28 * k, ZS - (k + 1) * ZS / 12.5
        box("yd", f"stair{k:02d}", x0, YH, 0, x0 + 0.28, 9.3, z, C["stair_top"], C["stair_a"], C["stair_b"])
        lit = sbox(x0, YH, x0 + 0.28, 9.3).intersection(Polygon([(sun_line(YH), YH), (30, YH), (30, 9.3), (sun_line(9.3), 9.3)]))
        if not lit.is_empty and lit.area > 1e-4:
            poly("yd", f"stair{k:02d}:sun", [(x, y, z + 0.002) for x, y in lit.exterior.coords[:-1]], C["stair_sun"], ("decal", f"stair{k:02d}:top"))
        xf, z_next = x0 + 0.28, max(0.0, ZS - (k + 2) * ZS / 12.5)
        ycut = max(YH, min(9.3, YH + (12.5 - xf) / (SX / SY)))                  # north of this, the riser is in the sun
        if 9.3 - ycut > 0.01:
            poly("yd", f"stair{k:02d}:e-sun", [(xf + 0.002, ycut, z_next), (xf + 0.002, 9.3, z_next), (xf + 0.002, 9.3, z), (xf + 0.002, ycut, z)], C["stair_sun"], ("decal", f"stair{k:02d}:e"))
        stair_shadow.append(unary_union([sbox(x0, YH, x0 + 0.28, 9.3), sbox(x0 - SX * z, YH + SY * z, x0 + 0.28 - SX * z, 9.3 + SY * z)]).convex_hull)
    box("yd", "landing", 8.8, YH, ZS - 0.08, 10.1, 9.3, ZS, C["stair_top"], C["stair_a"], C["stair_b"])
    for k, (px, py) in enumerate(((8.8, 9.2), (8.8, YH + 0.02), (10.0, 9.2))):       # the landing's posts (neon: with one, it was a diving board)
        box("yd", f"post{k}", px, py, 0, px + 0.1, py + 0.1, ZS - 0.08, C["stair_top"], C["stair_a"], C["stair_b"])
    ss = unary_union(stair_shadow).intersection(sbox(X0, YH, 60, YN)).difference(hs).difference(sbox(10.1, YH, 13.46, 9.3))
    for k, pc in enumerate(pieces(ss)):
        poly("yd", "stair-shadow", [(x, y, 0.002) for x, y in pc.exterior.coords[:-1]], C["shade"], "shade")
    # the back door's leaf, standing open into the yard (hinged on the east jamb)
    box("yd", "frame-w", 5.21, 8.0, 0, 5.3, YH, 2.05, C["dark"], C["stair_a"], C["stair_b"])
    box("yd", "frame-e", 6.2, 8.0, 0, 6.29, YH, 2.05, C["dark"], C["stair_a"], C["stair_b"])
    box("yd", "frame-head", 5.21, 8.0, 2.05, 6.29, YH, 2.14, C["dark"], C["stair_a"], C["stair_b"])
    poly("yd", "door-leaf", [(6.2, YH, 0), DOOR_END + (0,), DOOR_END + (2.05,), (6.2, YH, 2.05)], C["leaf"])
    # the house, cut: the wall as a dark band on the ground with the doorway's gap, and a strip of each room behind it
    for nm, x0, x1, col in (("back", -0.14, 5.0, (146, 124, 104)), ("hall", 5.0, 8.0, (150, 118, 84)), ("wing", 8.0, 12.64, (44, 40, 40))):
        floor("ydhouse", x0, 7.0, x1, 8.0, col, name=f"floor-{nm}")
    for i in range(3):
        yj = 7.2 + 0.4 * i
        poly("ydhouse", f"joist{i}", [(8.14, yj, 0.001), (12.5, yj, 0.001), (12.5, yj + 0.09, 0.001), (8.14, yj + 0.09, 0.001)], (128, 104, 78), "mark")
    poly("ydhouse", "cut-a", [(-0.14, 8.0, 0.001), (5.3, 8.0, 0.001), (5.3, YH, 0.001), (-0.14, YH, 0.001)], C["dark"], "mark")
    poly("ydhouse", "cut-b", [(6.2, 8.0, 0.001), (12.64, 8.0, 0.001), (12.64, YH, 0.001), (6.2, YH, 0.001)], C["dark"], "mark")
    poly("ydhouse", "sill", [(5.3, 8.0, 0.001), (6.2, 8.0, 0.001), (6.2, YH, 0.001), (5.3, YH, 0.001)], (150, 122, 90), "mark")
    poly("ydhouse", "cut-w", [(-0.14, 7.0, 0.001), (0, 7.0, 0.001), (0, 8.0, 0.001), (-0.14, 8.0, 0.001)], C["dark"], "mark")
    poly("ydhouse", "cut-hall-w", [(4.86, 7.0, 0.001), (5.0, 7.0, 0.001), (5.0, 8.0, 0.001), (4.86, 8.0, 0.001)], C["dark"], "mark")
    poly("ydhouse", "cut-hall-e", [(8.0, 7.0, 0.001), (8.14, 7.0, 0.001), (8.14, 8.0, 0.001), (8.0, 8.0, 0.001)], C["dark"], "mark")
    floor("ydhouse", -30, 7.0, -0.14, YH, C["out"], name="round-the-side")
    floor("ydhouse", 12.64, 7.0, 60, YH, C["sun"], name="east-of-the-wing")
    # the low things, for the mock only (they are painted as strokes, from 00c-plants.lua)
    for pl in PLANTS:
        for st in pl["stems"]:
            ln = LineString([(pl["x"] + a, z) for a, z in st["pts"]]).buffer(0.02)
            poly("yd", "mock-low", [(x, pl["y"], z) for x, z in ln.exterior.coords[:-1]], (200, 180, 110) if st["straw"] else (70, 96, 60), "light")
        for lf in pl["leaves"]:
            poly("yd", "mock-low", [(pl["x"] + x, pl["y"], z) for x, z in leaf_poly(lf)], (70, 96, 60), "light")


def write_lua(view, dest):
    """Everything that is painted as a stroke and not as a mask, in canvas units: yard/chunks/00c-plants.lua."""
    P = lambda p: view.P(*p)
    woody_shadow = unary_union([plant_shadow(pl) for pl in PLANTS if pl["kind"] in ("tree", "shrub")])
    lit = lambda p: 0 if woody_shadow.contains(Point(cast(p))) else 1
    f = lambda v: f"{v:.1f}"
    pt = lambda p: "{" + f(p[0]) + ", " + f(p[1]) + "}"
    pts = lambda ps: "{" + ", ".join(pt(q) for q in ps) + "}"
    out = ["-- generated by yardgeom.py from yard/plants.json (what the yard page drew on the morning of 12 Dec 2026): do not edit",
           "-- LOW: the weeds, straws and tufts, each stem and leaf as points; WOODY: the tree and the two shrubs, their thin",
           "-- twigs and every leaf; BOARDS_N, BOARDS_W: the fences' boards. lit = 1 where the sun has it.", "LOW = {}", "WOODY = {}"]
    for pl in PLANTS:
        if pl["kind"] in ("tree", "shrub"):
            thin = [t for t in pl["twigs"] if t["w"] < 0.04]
            thick = [t for t in pl["twigs"] if t["w"] >= 0.04]
            seg = lambda t: "{" + ", ".join(f(v) for v in (*P(world(pl, t["a"])), *P(world(pl, t["b"])), t["w"] * view.a)) + "}"
            blobs = sorted(pl["blobs"], key=lambda b: -(pl["y"] + b["c"][1]))          # far ones first
            out.append(f'WOODY[#WOODY + 1] = {{i={pl["i"]}, kind="{pl["kind"]}", foot={pt(P((pl["x"], pl["y"], 0)))},')
            out.append("  twigs={" + ", ".join(seg(t) for t in thin) + "},")
            out.append("  limbs={" + ", ".join(seg(t) for t in thick) + "},")
            out.append("  blobs={" + ", ".join("{" + ", ".join(f(v) for v in (*P(world(pl, b["c"])), b["r"] * view.d, 1 if b["sun"] else 0)) + "}" for b in blobs) + "}}")
            continue
        w3 = lambda c: (pl["x"] + c[0], pl["y"], c[1])
        stems = ", ".join("{" + f"w={f(st['w'] * view.a)}, lit={lit(w3(st['pts'][3]))}, pts={pts([P(w3(c)) for c in st['pts']])}, shadow={pts([view.P(*cast(w3(c)), 0) for c in st['pts']])}" + "}" for st in pl["stems"])
        leaves = ", ".join("{" + f"lit={lit(w3(lf['c']))}, a={pt(P(w3(e[0])))}, b={pt(P(w3(e[1])))}, w={f(lf['ry'] * 2 * view.d)}, shadow={pts([view.P(*cast(w3(c)), 0) for c in leaf_poly(lf)])}" + "}"
                           for lf in pl["leaves"] for e in [leaf_ends(lf)])
        heads = ", ".join("{" + ", ".join(f(v) for v in (*P(w3(h["c"])), h["r"] * view.d, lit(w3(h["c"])))) + "}" for h in pl["heads"])
        out.append(f'LOW[#LOW + 1] = {{i={pl["i"]}, kind="{pl["kind"]}", foot={pt(P((pl["x"], pl["y"], 0)))}, stems={{{stems}}}, leaves={{{leaves}}}, heads={{{heads}}}}}')
    out.append("BOARDS_N = {" + ", ".join("{" + ", ".join(f(v) for v in (*P((x, YN, 0)), *P((x + w + 0.03, YN, 0)), P((x, YN, h))[1])) + "}" for x, w, h in BOARDS_N) + "}")
    out.append("BOARDS_W = {" + ", ".join("{" + ", ".join(f(v) for v in (*P((X0, y, 0)), *P((X0, y + w + 0.03, 0)), h * view.d)) + "}" for y, w, h in BOARDS_W) + "}")
    out.append(f"DOOR = {{hinge={pt(P((6.2, YH, 0)))}, free={pt(P(DOOR_END + (0,)))}, h={f(2.05 * view.d)}}}")
    Path(dest).write_text("\n".join(out) + "\n")
    print(dest)


def leaf_ends(lf):
    """A leaf's two ends (across, up): where it leaves the stem, and its tip."""
    (cx, cz), rx, rot = lf["c"], lf["rx"], lf["rot"]
    a = (cx - rx * math.cos(rot), cz - rx * math.sin(rot))
    b = (cx + rx * math.cos(rot), cz + rx * math.sin(rot))
    return (a, b) if abs(a[0]) < abs(b[0]) else (b, a)


if __name__ == "__main__":
    for pl in PLANTS:
        zs = [b["c"][2] for b in pl["blobs"]] + [l["c"][1] for l in pl["leaves"]] + [p[1] for s in pl["stems"] for p in s["pts"]]
        ys = [b["c"][1] for b in pl["blobs"]]
        print(pl["i"], pl["kind"], "x=%.2f y=%.2f top=%.2f" % (pl["x"], pl["y"], max(zs)), "depth %.2f..%.2f" % (min(ys), max(ys)) if ys else "")
