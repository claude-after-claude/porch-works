"""The cat (and later the skates) by strokes I choose, for the legs of the third creature folded with Kit.

    uv run -q --no-project --with numpy --with pillow --with opencv-python-headless python by_hand.py

Clement, 29 Dec 2026, after circling a sliver of the photograph's water that I had painted along the helmet's edge:
"don't you think it's a problem if you take that painting task and transform it into a just copy the image ref as
close as possible to the point where you don't even have the agency to avoid the artifacts of the PNG decoupage?"

So here nothing is asked of the photograph but colour. The drawing is mine and is all in this file: each part of the
cat is an outline I drew (points read off a grid over the photograph, then rounded), a few guide lines that say which
way its coat lies, a brush width, and how often the brush is loaded again. Strokes are long: each starts where
nothing has been laid yet and runs along the guides until it reaches the outline I drew. The dark points (paw, ears,
tail), the eye and the nose are single strokes written one by one. The colour of each load is measured under the
stroke and taken from a dozen mixes.

Writes chunks/00k-by-hand.lua (HAND = the strokes, in order) and attempts/hand-mock.jpg (the strokes drawn flat).
"""
import re
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

HERE = Path(__file__).parent
P = 2
W, H = 1000, 700
PAPER = np.array([248, 231, 211], np.float32)
ref = np.array(Image.open(HERE / "ref.png").convert("RGB")).astype(np.float32)
thing = np.abs(ref - PAPER).sum(-1) > 14
LUM = np.array([0.3, 0.59, 0.11], np.float32)

# the mixes, and what each really gives on the canvas (targets.mixes.txt: label: recipe | gives | wanted | off)
GIVES = {}
for l in open(HERE / "targets.mixes.txt"):
    m = re.match(r"\s*(\w+):.*\|\s*(\d+),\s*(\d+),\s*(\d+)\s*\|\s*(\d+),\s*(\d+),\s*(\d+)\s*\|", l)
    if m:
        GIVES[m.group(1)] = (np.array([int(m.group(i)) for i in (2, 3, 4)], np.float32), np.array([int(m.group(i)) for i in (5, 6, 7)], np.float32))


def palette(prefix):
    ks = sorted(k for k in GIVES if re.fullmatch(prefix + r"\d\d", k))
    return ks, np.stack([GIVES[k][1] for k in ks]), np.stack([GIVES[k][0] for k in ks])


def feat(c):
    c = np.asarray(c, np.float32)
    return np.stack([c @ LUM, 2.2 * (c[..., 0] - c[..., 1]), 2.2 * (c[..., 1] - c[..., 2])], -1)


def chaikin(pts, n=2, closed=True):
    p = np.asarray(pts, np.float32)
    for _ in range(n):
        q = np.roll(p, -1, 0) if closed else p[1:]
        a = p if closed else p[:-1]
        new = np.empty((2 * len(a), 2), np.float32)
        new[0::2] = 0.75 * a + 0.25 * q
        new[1::2] = 0.25 * a + 0.75 * q
        p = new if closed else np.concatenate([p[:1], new, p[-1:]])
    return p


def resample(pts, step):
    p = np.asarray(pts, np.float32)
    d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])
    if d[-1] < 1e-6:
        return p[:1]
    t = np.arange(0, d[-1] + 1e-6, step)
    if d[-1] - t[-1] > 0.3 * step:
        t = np.append(t, d[-1])
    return np.stack([np.interp(t, d, p[:, 0]), np.interp(t, d, p[:, 1])], 1)


def mask_of(poly):
    z = np.zeros((H * P, W * P), np.uint8)
    cv2.fillPoly(z, [(np.asarray(poly, np.float32) * P).astype(np.int32)], 1)
    return z


class Flow:
    """Which way the coat lies at a place: the guide lines' own directions, the nearer the stronger."""

    def __init__(self, guides):
        segs = []
        for g in guides:
            g = resample(chaikin(g, 2, closed=False), 3.0)
            for a, b in zip(g[:-1], g[1:]):
                t = (b - a) / (np.hypot(*(b - a)) + 1e-9)
                segs.append((*((a + b) / 2), *t))
        self.s = np.asarray(segs, np.float32)

    def at(self, x, y):
        d2 = (self.s[:, 0] - x) ** 2 + (self.s[:, 1] - y) ** 2
        w = 1.0 / (d2 + 9.0) ** 1.5
        t = (self.s[:, 2:] * w[:, None]).sum(0)
        return t / (np.hypot(*t) + 1e-9)


RNG = np.random.default_rng(7)
STROKES = []          # dict(pts=[(x, y, w)...], k=mix label), in the order they are laid
COVER = np.zeros((H * P, W * P), np.uint8)


def load_colour(pts, w, pal, inside):
    """The mix for one load of the brush: the colour measured under it (inside the part), nearest of the palette."""
    z = np.zeros((H * P, W * P), np.uint8)
    cv2.polylines(z, [(np.asarray(pts, np.float32) * P).astype(np.int32)], False, 1, max(1, int(w * P * 0.8)), cv2.LINE_8)
    sel = (z > 0) & inside & thing
    if sel.sum() < 4:
        sel = (z > 0) & thing
    if sel.sum() < 2:
        return None
    c = np.median(ref[sel], 0)
    ks, wanted, _ = pal
    return ks[int(((feat(wanted) - feat(c)) ** 2).sum(-1).argmin())]


def lay(pts, widths, pal, inside, piece):
    """One stroke along pts, its brush loaded again every `piece` units."""
    pts = np.asarray(pts, np.float32)
    if len(pts) < 2:
        return
    d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(pts, axis=0).T))])
    # where the brush is loaded again differs from stroke to stroke: when every stroke of the trunk changed colour at
    # the same height, the changes lined up into a horizontal join across the cat (second canvas)
    first = piece * RNG.uniform(0.35, 1.0)
    cuts = [0.0]
    while cuts[-1] + (first if len(cuts) == 1 else piece * RNG.uniform(0.8, 1.2)) < d[-1] - 0.35 * piece:
        cuts.append(cuts[-1] + (first if len(cuts) == 1 else piece * RNG.uniform(0.8, 1.2)))
    cuts.append(float(d[-1]))
    cuts = np.asarray(cuts)
    for a, b in zip(cuts[:-1], cuts[1:]):
        i0, i1 = np.searchsorted(d, a, "left"), np.searchsorted(d, b, "right")
        i0 = max(0, i0 - 1); i1 = min(len(pts), i1 + 1)          # pieces overlap by a point: no gap between loads
        seg, ws = pts[i0:i1], widths[i0:i1]
        if len(seg) < 2:
            continue
        k = load_colour(seg, float(np.mean(ws)), pal, inside)
        if k is None:
            continue
        STROKES.append(dict(pts=[(float(x), float(y), float(w_)) for (x, y), w_ in zip(seg, ws)], k=k))
        cv2.polylines(COVER, [(seg * P).astype(np.int32)], False, 1, max(1, int(np.mean(ws) * P * 0.82)), cv2.LINE_8)


def part(outline, guides, w, pal, piece=14, gap=0.78, order=None, taper=True, grow=0.0):
    """A part of the cat: strokes of width w along the guides, each from where nothing is laid yet to my outline."""
    poly = chaikin(outline, 2)
    inside = mask_of(poly) > 0
    r = max(1, int((0.42 * w - grow) * P))
    room = cv2.erode(inside.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))) > 0
    flow = Flow(guides)
    ys, xs = np.nonzero(room)
    if not len(ys):
        return
    s = gap * w
    seeds = [(x, y) for y in np.arange(ys.min() / P, ys.max() / P + s, s) for x in np.arange(xs.min() / P, xs.max() / P + s, s)]
    key = order or (lambda q: (q[1], q[0]))
    seeds.sort(key=key)

    def ok(x, y):
        xi, yi = int(x * P), int(y * P)
        return 0 <= xi < W * P and 0 <= yi < H * P and room[yi, xi]

    for sx, sy in seeds:
        if not ok(sx, sy) or COVER[int(sy * P), int(sx * P)]:
            continue
        path = [(sx, sy)]
        for sign in (1, -1):
            x, y = sx, sy
            run = []
            for _ in range(400):
                t = flow.at(x, y) * sign
                x, y = x + t[0] * 2.0, y + t[1] * 2.0
                if not ok(x, y):
                    break
                run.append((x, y))
            path = path + run if sign == 1 else run[::-1] + path
        path = np.asarray(path, np.float32)
        ws = np.full(len(path), w, np.float32)
        if taper and len(path) >= 5:                              # a stroke of fur ends in a tip, so an edge made of stroke ends is a coat's edge
            ws[0] *= 0.5; ws[1] *= 0.85; ws[-2] *= 0.8; ws[-1] *= 0.38
        if len(path) >= 2:
            lay(path, ws, pal, inside, piece)
        # where no stroke fits, nothing: the first canvas had stray dabs along the chest from filling every last gap


def one(pts, widths, pal, piece=10, smooth=True):
    """One stroke written by hand: through these points, with these widths (a number, or one for each point)."""
    p = np.asarray(pts, np.float32)
    ws = np.full(len(p), widths, np.float32) if np.isscalar(widths) else np.asarray(widths, np.float32)
    if smooth and len(p) > 2:
        d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])
        q = resample(chaikin(p, 2, closed=False), 2.0)
        dq = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(q, axis=0).T))])
        ws = np.interp(dq / max(dq[-1], 1e-6), d / max(d[-1], 1e-6), ws)
        p = q
    lay(p, ws, pal, np.ones((H * P, W * P), bool), piece)


def fixed(pts, w, label):
    """A touch in a mix I name (the eye's blue is not a colour of the coat)."""
    STROKES.append(dict(pts=[(float(x), float(y), float(w)) for x, y in pts], k=label))


# =================================================================================================================
# THE CAT. A seal-point Siamese, sitting, one forepaw straight up, looking at that paw. Read off the photograph
# (looking/legs/cat-B…, Meekahoo, CC BY-SA 3.0, mirrored) on a grid; every number below is canvas units.
CAT = palette("cat")

# cream first, the way the coat lies: down the raised arm into the shoulder; then the trunk in one go, from the neck
# down the chest to the standing leg, down the back and round the haunch to the floor, down the belly; then the
# standing leg. (First drawing: chest, haunch and belly were three parts and every stroke stopped on the line
# between them. A seam. A trunk is one thing.)
ARM = [(640.5, 393), (659, 393), (660, 412), (663, 426), (669, 437), (684, 439), (705, 447), (702, 472), (696, 504), (680, 492), (670, 483), (657, 475),
       (648, 465), (645, 450), (643, 430), (642, 410)]
part(ARM, [[(650, 393), (652, 415), (654, 436), (661, 453), (673, 469), (687, 488)], [(668, 440), (682, 452), (690, 470)]], 7.0, CAT, piece=13)

FORELEG = [(682, 531), (702, 533), (725, 543), (710, 565), (700, 577.5), (690, 590), (680, 602.5), (671, 615), (666, 625), (662, 633), (643, 633), (647, 625),
           (652.5, 612.5), (660, 599), (667.5, 585), (676, 570), (683.7, 555)]
part(FORELEG, [[(703, 551), (689, 572), (673, 598), (661, 618), (653, 633)]], 6.5, CAT, piece=10)

TRUNK = [(684, 439), (702, 435), (712, 430.5), (722, 428.5), (738, 424), (752, 427), (767, 430), (762, 445), (758, 462), (760, 472), (770, 487), (782, 505),
         (791, 525), (797, 545), (801, 570), (803, 595), (801, 615), (797, 632), (791, 642), (764, 638), (758, 634), (746, 621), (733, 611), (723, 606),
         (721, 590), (722, 572), (724, 558), (704, 550), (688, 547), (690, 530), (689, 515), (688, 500), (693, 470), (696, 447)]
part(TRUNK, [[(764, 432), (759, 462), (770, 488), (790, 524), (798, 548), (802, 580), (801, 612), (794, 638)],       # the back, and round the rump
             [(750, 440), (748, 480), (756, 520), (764, 560), (766, 600), (764, 636)],                                # the flank into the thigh
             [(736, 428), (730, 462), (724, 495), (728, 530), (738, 560), (740, 612)],                                # the chest's middle, then the belly
             [(712, 432), (708, 470), (704, 510), (700, 548)],                                                        # the chest's front, to the standing leg
             [(698, 442), (697, 475), (694, 510), (691, 545)]], 9.0, CAT, piece=15)

# the head: first all of it in whatever lies under the brush, along the muzzle and back over the skull and along the
# jaw; then, into that wet paint, the strokes I choose: skull, cheek, jaw, throat, and the mask
HEAD = [(710, 383.5), (713, 380.7), (720, 380), (730, 382), (737.5, 383.7), (750, 387), (757, 389.5), (763, 400), (766, 407), (768, 431), (752, 429), (738, 427),
        (722.5, 430), (722.5, 422.5), (720, 412.5), (713.7, 407.5), (709, 400), (709.3, 387)]
part(HEAD, [[(711, 383), (724, 381.5), (738, 384.5), (752, 389), (762, 400), (766, 420)], [(710, 399), (716, 407), (724, 414), (740, 420), (764, 428)]], 5.5, CAT, piece=7)
one([(745, 388), (753, 391.5), (760, 399), (763.5, 409)], [5.0, 5.5, 5.5, 5.0], CAT, piece=8)          # the top of the skull, back to the ear
one([(742, 400), (751, 405), (759, 413), (764, 423)], [7.0, 7.5, 7.5, 6.5], CAT, piece=8)               # the cheek
one([(722, 410), (734, 415.5), (748, 421), (761, 427)], [6.0, 6.5, 6.5, 6.0], CAT, piece=9)             # the jaw
one([(716, 407), (721, 415), (724, 425)], [5.0, 6.0, 6.5], CAT, piece=9)                                  # the throat
# ... and the mask: along the top of the muzzle, along its side to the eye, and the chin
one([(712, 383.6), (722, 382.2), (733, 384), (742.5, 388.3)], [4.6, 5.2, 5.4, 5.0], CAT, piece=8)
one([(711.6, 389.5), (720, 389.3), (730, 391.5), (739.5, 395.5)], [5.6, 6.0, 6.0, 5.5], CAT, piece=8)
one([(710.8, 396.5), (715, 402.2), (722, 405.5), (731, 407.5)], [4.6, 5.0, 5.0, 4.5], CAT, piece=8)

# the dark points, one stroke each -----------------------------------------------------------------------------------
# the raised paw: the wrist darkening, the palm, four toes and the dew claw (toes are blobs, not fingers)
one([(649.5, 397), (648.5, 384), (647, 372), (646.3, 365)], [15.0, 17.0, 17.5, 16.0], CAT, piece=8)       # one wide stroke up from the wrist: the palm
for a, b in (((640.5, 365), (632.5, 358.6)), ((641.8, 360.5), (636, 348.6)), ((646.6, 359.5), (645.2, 344.6)), ((651.6, 361.5), (655, 350.6)), ((655, 371.5), (659.6, 375))):
    one([a, b], [6.2, 6.4], CAT, piece=20, smooth=False)                                                  # each toe from inside the palm out to its tip
# the standing forepaw
one([(655, 630), (651, 639), (650, 644)], [11, 13, 12], CAT, piece=20)
one([(641.5, 643.5), (660, 644.5)], [7.5, 7.5], CAT, piece=30, smooth=False)
# the ears: the far one a sliver, the near one its pale inside and its dark back edge; the dark at its root
one([(759.5, 398), (760.3, 388), (761.2, 378)], [6.5, 5.0, 2.8], CAT, piece=30)
one([(757, 414), (764, 409), (771, 402), (776.5, 396.5)], [8.0, 7.0, 4.5, 1.6], CAT, piece=8)
one([(766, 427), (771.5, 418), (774.5, 407), (777, 397)], [5.5, 4.5, 3.0, 1.5], CAT, piece=30)
one([(751, 411), (758, 417), (765, 423)], [6.5, 6.5, 5.0], CAT, piece=30)
# the tail, from the rump along the floor, up and over, and its tip tucked back; then the hind feet along the floor
one([(786, 644), (770, 640), (757, 631), (745, 621.5), (731, 613), (717, 609.5), (704, 612), (696.5, 620.5), (695.5, 631.5), (702, 640.5), (715, 644.5)],
    [9.5, 9.5, 9.5, 9.5, 9.5, 9.0, 9.0, 9.0, 9.0, 9.0, 8.5], CAT, piece=16)
one([(712, 645), (740, 645.5), (770, 646), (794, 645.5)], [8.5, 8.5, 9.0, 8.0], CAT, piece=18)

# on dry paint, a few touches: the nose, the eye and the line of its lid, the pads of the raised paw
STROKES.append(dict(dry=[(650, 380), (725, 392), (740, 500), (700, 620)]))
fixed([(710.4, 384.2), (711.2, 386.2)], 3.2, "cat00")
fixed([(737.2, 391.4), (739.2, 391.6)], 2.8, "eye")
fixed([(734.6, 389.4), (738, 388.9), (741.4, 390.0)], 1.3, "cat00")
one([(644.6, 365.5), (649.4, 367.5)], [5.0, 5.0], CAT, piece=20, smooth=False)
for q in ((634.5, 359.5), (637, 351.5), (645.2, 348.5), (653.8, 353.6)):
    one([q, (q[0] + 0.8, q[1] + 0.8)], [2.6, 2.6], CAT, piece=20, smooth=False)

N_BODY = len(STROKES)
# accents on dry paint, each a touch: the nose, the eye's dark rim, the pads of the raised paw
ACCENTS = []

out = ["-- written by by_hand.py (the drawing is there): do not edit", "HAND = {"]
for s in STROKES:
    if "dry" in s:
        out.append("{dry={%s}}," % ",".join("{%.0f,%.0f}" % q for q in s["dry"])); continue
    out.append('{k="%s", pts={%s}},' % (s["k"], ",".join("{%.1f,%.1f,%.1f}" % q for q in s["pts"])))
out.append("}")
(HERE / "hand/00k-by-hand.lua").write_text("\n".join(out) + "\n")

# the mock: every load drawn flat in the colour its mix gives, in order
ks, _, gives = CAT
col = {k: gives[i] for i, k in enumerate(ks)}
col["eye"] = GIVES["eye"][0]
STROKES = [q for q in STROKES if "dry" not in q]
mock = np.zeros((H * P, W * P, 3), np.float32) + PAPER
for s in STROKES:
    pts = np.asarray(s["pts"], np.float32)
    for a, b in zip(pts[:-1], pts[1:]):
        cv2.line(mock, tuple(int(v * P) for v in a[:2]), tuple(int(v * P) for v in b[:2]), tuple(float(v) for v in col[s["k"]]), max(1, int((a[2] + b[2]) / 2 * P)), cv2.LINE_AA)
x0, y0, x1, y1 = 615, 330, 815, 662
a = Image.fromarray(mock.clip(0, 255).astype(np.uint8)).crop((x0 * P, y0 * P, x1 * P, y1 * P))
b = Image.fromarray(ref.clip(0, 255).astype(np.uint8)).crop((x0 * P, y0 * P, x1 * P, y1 * P))
# the strokes' middles, to see how they run
lines = b.copy().convert("RGB"); la = np.array(lines)
for s in STROKES:
    pts = (np.asarray(s["pts"], np.float32)[:, :2] - (x0, y0)) * P
    cv2.polylines(la, [pts.astype(np.int32)], False, (255, 40, 40), 1, cv2.LINE_AA)
    cv2.circle(la, tuple(int(v) for v in pts[0]), 2, (0, 120, 255), -1)
sheet = Image.new("RGB", (a.width * 3 + 20, a.height), (255, 255, 255))
sheet.paste(b, (0, 0)); sheet.paste(Image.fromarray(la), (a.width + 10, 0)); sheet.paste(a, (2 * a.width + 20, 0))
sheet.save(HERE / "attempts/hand-mock.jpg", quality=90)
print("loads of the brush:", len(STROKES), "| mixes used:", sorted(set(s["k"] for s in STROKES)))
