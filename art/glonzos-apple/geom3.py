"""glonzo's apple, third build. Where everything is, in canvas units (1000 wide, 1100 high).

The apple is eaten all round its middle, the way a core is. What is left: a cap of skin on top (the cranium),
a band of skin at the base, and between them the bitten flesh, which is the face. The two deepest bites went in
under the cap (sockets), the bite in the middle reached the core's seed chamber (nose), and the last bite left
a row of tooth marks along the bottom of the flesh (teeth); the two outer ones tore down through the skin of the
base (fangs). Time runs left to right: sound on the left, rotten on the right, and the whole fruit leans that way.

`python3 geom3.py mock out.png` draws the flat tones; `python3 geom3.py lua > chunks-3/00b-where.lua` writes the shapes.
"""
import math, random, sys

W, H = 1000, 1100
S = 1.15                      # size of the fruit
BASE = (462, 872)             # where it rests on the table
LEAN = math.radians(5.5)      # clockwise, toward the rot
TABLE_Y = 628                 # the table's far edge
random.seed(7)


def to_canvas(x, y):
    """local (x right, y up from the fruit's middle) -> canvas"""
    y0 = y + 257                                  # up from the base
    c, s = math.cos(-LEAN), math.sin(-LEAN)
    xr, yr = x * c - y0 * s, x * s + y0 * c
    return (BASE[0] + S * xr, BASE[1] - S * yr)


def outline(n=120):
    pts = []
    for i in range(n):
        t = 2 * math.pi * i / n
        x = 300 * math.cos(t) * (1 + 0.10 * math.sin(t))
        y = 275 * math.sin(t) - 18 * math.cos(2 * t)
        pts.append((x, y))
    return pts


def half_width(y):
    """half width of the whole fruit at local height y"""
    best = 0
    for x, yy in outline(720):
        if abs(yy - y) < 2.5:
            best = max(best, abs(x))
    return best


def ragged(pts, amp, seed):
    r = random.Random(seed)
    out = []
    for i, (x, y) in enumerate(pts):
        out.append((x + r.uniform(-amp, amp), y + r.uniform(-amp, amp)))
    return out


def cap_edge(x):
    """the torn lower edge of the cap: lowest at the front, rising to the sides"""
    return 62 + 46 * (x / 270) ** 2 + 7 * math.sin(x * 0.045 + 1.3) + 4 * math.sin(x * 0.13)


def base_edge(x):
    """the torn upper edge of the base band"""
    return -160 + 34 * (x / 250) ** 2 + 6 * math.sin(x * 0.05 + 0.4) + 3 * math.sin(x * 0.15 + 2)


def flesh_half(y, side):
    """half width of the flesh at height y: widest under the cap, a waist below the middle"""
    top, waist, bot = 276, 150, 250
    t = (y - (-130)) / (100 - (-130))            # 0 at the base band, 1 under the cap
    t = max(0.0, min(1.0, t))
    w = waist + (top - waist) * t ** 3.2 + (bot - waist) * (1 - t) ** 3.4 + 16 * t * (1 - t)
    if side > 0:
        w -= 12 * math.sin(math.pi * t)           # the rotten side has sunk in
    return w


def cap_half():
    """everything above the cap's torn edge (the cap is this inside the outline)"""
    xs = [-330 + i * 5 for i in range(133)]
    return [(-330, 400)] + [(x, cap_edge(x)) for x in xs] + [(330, 400)]


def flesh():
    left, right = [], []
    for i in range(0, 41):
        y = -190 + (150 + 190) * i / 40
        left.append((-flesh_half(y, -1) + 5 * math.sin(y * 0.09), y))
        right.append((flesh_half(y, 1) + 5 * math.sin(y * 0.11 + 1), y))
    return left + right[::-1]


def base_half():
    xs = [-330 + i * 5 for i in range(133)]
    return [(-330, -400)] + [(x, base_edge(x)) for x in xs] + [(330, -400)]


def socket(cx, cy, w, h, seed, tilt=0.0):
    """a bite two teeth wide: the top edge is two lobes with a point of flesh between them"""
    r = random.Random(seed)
    pts = []
    n = 28
    for i in range(n):
        t = 2 * math.pi * i / n
        x, y = math.cos(t), math.sin(t)
        rad = 1.0
        if y > 0:                                   # top: two lobes
            rad *= 1 - 0.24 * math.exp(-(x / 0.22) ** 2) + 0.06 * abs(x)
        else:
            rad *= 1 - 0.10 * abs(x) ** 3
        rad *= 1 + r.uniform(-0.05, 0.05)
        px, py = x * rad * w / 2, y * rad * h / 2
        c, s = math.cos(tilt), math.sin(tilt)
        pts.append((cx + px * c - py * s, cy + px * s + py * c))
    return pts


def nose():
    # the seed chamber: a pointed arch, split by the core's own wall
    return [(-6, -22), (10, -40), (20, -66), (22, -92), (10, -104), (-4, -98), (-18, -104), (-30, -90), (-28, -64), (-18, -40)]


SOCKET_L = socket(-98, 14, 112, 92, 3, tilt=0.10)
SOCKET_R = socket(88, 8, 118, 100, 5, tilt=-0.12)

# the tooth marks: each a quad (top left, top right, bottom right, bottom left) in local units, none like its
# neighbour. The outer two are the fangs: they taper to a point and tear down through the skin of the base.
TEETH = []
_r = random.Random(11)
_x = -132
for i in range(10):
    fang = i in (0, 9)
    wdt = 20 if fang else _r.choice([17, 20, 23, 26, 29])
    if i == 6: wdt = 14                                  # one narrow, where a tooth is chipped
    x = _x + wdt / 2
    top = -108 - _r.uniform(0, 9) + 5 * (x / 130) ** 2 - (10 if fang else 0)
    bot = base_edge(x) + _r.uniform(-7, 6)
    tilt = _r.uniform(-3.5, 3.5)
    if fang:
        tip = (x + (7 if i == 0 else -4), base_edge(x) - 74 - (0 if i == 0 else 12))
        q = [(x - wdt / 2, top), (x + wdt / 2, top), (x + wdt / 2 - 3, base_edge(x) - 20), tip, (x - wdt / 2 + 3, base_edge(x) - 24)]
    else:
        q = [(x - wdt / 2 + tilt, top), (x + wdt / 2 + tilt, top + _r.uniform(-3, 3)), (x + wdt / 2 - 1.5 - tilt, bot), (x - wdt / 2 + 1.5 - tilt, bot + _r.uniform(-3, 3))]
    TEETH.append((q, fang))
    _x += wdt + _r.choice([1.5, 2.5, 3.5]) + (9 if i == 3 else 0)   # and a gap

CRACK = [(42, 262), (60, 232), (74, 208), (92, 176), (100, 150), (118, 124), (124, 100)]      # the skin gives way
FOLD = [(150, -182), (196, -198), (236, -190), (262, -168)]                                  # the base buckles
STEM = [(6, 262), (14, 300), (30, 332), (52, 352)]
HOLLOW = (4, 258, 62, 17)
GLINT = [(-190, 196), (-168, 222), (-140, 240)]


def C(pts):
    return [to_canvas(x, y) for x, y in pts]


def shapes():
    d = {
        "OUTLINE": C(outline()),
        "CAPHALF": C(cap_half()),
        "FLESH": C(flesh()),
        "BASEHALF": C(base_half()),
        "SOCKET_L": C(SOCKET_L),
        "SOCKET_R": C(SOCKET_R),
        "NOSE": C(nose()),
        "CRACK": C(CRACK), "FOLD": C(FOLD), "STEM": C(STEM), "GLINT": C(GLINT),
    }
    return d


def mock(path):
    from PIL import Image, ImageDraw, ImageChops
    im = Image.new("RGB", (W, H), (38, 33, 30))
    dr = ImageDraw.Draw(im)
    dr.rectangle([0, TABLE_Y, W, H], fill=(112, 96, 74))
    sh = shapes()
    bx, by = to_canvas(60, -250)
    dr.ellipse([bx - 250, by - 34, bx + 520, by + 52], fill=(48, 40, 34))

    def M(pts):
        m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).polygon(pts, fill=255); return m
    out = M(sh["OUTLINE"]); capm = ImageChops.multiply(out, M(sh["CAPHALF"])); basem = ImageChops.multiply(out, M(sh["BASEHALF"]))
    fleshm = ImageChops.subtract(ImageChops.subtract(ImageChops.multiply(M(sh["FLESH"]), out), capm), basem)
    fruit = ImageChops.lighter(ImageChops.lighter(capm, basem), fleshm)
    im.paste((124, 42, 34), mask=basem); im.paste((214, 204, 160), mask=fleshm); im.paste((128, 40, 32), mask=capm)
    # the cap's shadow on the flesh under it
    edge = C([(x, cap_edge(x)) for x in range(-300, 301, 6)] + [(x, cap_edge(x) - 20 - 14 * (1 - abs(x) / 300)) for x in range(300, -301, -6)])
    im.paste((150, 132, 96), mask=ImageChops.multiply(M(edge), fleshm))
    ov = Image.new("L", (W, H), 0); od = ImageDraw.Draw(ov)
    for x in range(W):
        lx = (x - BASE[0]) / S
        v = max(0, min(1, (lx + 40) / 300))
        od.line([x, 0, x, H], fill=int(150 * v * v))
    im.paste((52, 38, 26), mask=ImageChops.multiply(ov, fruit))
    dr = ImageDraw.Draw(im)
    dr.polygon(sh["SOCKET_L"], fill=(92, 66, 40)); dr.polygon(sh["SOCKET_R"], fill=(44, 32, 24)); dr.polygon(sh["NOSE"], fill=(34, 26, 20))
    for q, fang in TEETH:
        dr.polygon(C(q), fill=(232, 224, 186), outline=(150, 132, 96))
    dr.line(sh["CRACK"], fill=(20, 14, 12), width=4); dr.line(sh["FOLD"], fill=(20, 14, 12), width=5)
    dr.line(sh["STEM"], fill=(40, 28, 20), width=7); dr.line(sh["GLINT"], fill=(235, 225, 215), width=5)
    hx, hy = to_canvas(HOLLOW[0], HOLLOW[1])
    dr.ellipse([hx - HOLLOW[2] * S, hy - HOLLOW[3] * S, hx + HOLLOW[2] * S, hy + HOLLOW[3] * S], fill=(60, 26, 22))
    im.save(path)


def lua():
    out = ["-- written by geom3.py: where everything is", f"TABLE_Y = {TABLE_Y}", f"APPLE_S = {S}",
           f"BASE_X, BASE_Y = {BASE[0]}, {BASE[1]}", f"LEAN = {LEAN:.5f}"]
    for name, pts in shapes().items():
        out.append(f"P_{name} = {{" + ", ".join(f"{{{x:.1f}, {y:.1f}}}" for x, y in pts) + "}")
    out.append("TEETH = {" + ", ".join(
        "{pts={" + ", ".join(f"{{{a:.1f}, {b:.1f}}}" for a, b in C(q)) + f"}}, fang={'true' if fang else 'false'}}}" for q, fang in TEETH) + "}")
    hx, hy = to_canvas(HOLLOW[0], HOLLOW[1])
    out.append(f"HOLLOW = {{{hx:.1f}, {hy:.1f}, {HOLLOW[2] * S:.1f}, {HOLLOW[3] * S:.1f}}}")
    # local coordinates of a canvas point, for fields
    out.append("""function LOCAL(X, Y)
  local xr, yr = (X - BASE_X) / APPLE_S, (BASE_Y - Y) / APPLE_S
  local c, s = math.cos(LEAN), math.sin(LEAN)
  return xr * c - yr * s, xr * s + yr * c - 257
end""")
    out.append("""function TOCANVAS(x, y)
  local y0 = y + 257; local c, s = math.cos(-LEAN), math.sin(-LEAN)
  return BASE_X + APPLE_S * (x * c - y0 * s), BASE_Y - APPLE_S * (x * s + y0 * c)
end
function PT(x, y) local X, Y = TOCANVAS(x, y); return {X, Y} end
function CAP_EDGE(x) return 62 + 46 * (x / 270) ^ 2 + 7 * math.sin(x * 0.045 + 1.3) + 4 * math.sin(x * 0.13) end
function BASE_EDGE(x) return -160 + 34 * (x / 250) ^ 2 + 6 * math.sin(x * 0.05 + 0.4) + 3 * math.sin(x * 0.15 + 2) end""")
    print("\n".join(out))


if __name__ == "__main__":
    if sys.argv[1] == "mock":
        mock(sys.argv[2])
    else:
        lua()
