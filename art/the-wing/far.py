"""Across the street, and our own eave: what stands against the sky in "The lamp, seen from the joists".

    uv run -q --no-project --with numpy --with pillow --with scipy --with opencv-python-headless python far.py mock [out.png]

Clement, 27 Dec 2026, drew a red line round the far houses' roofline, the notch between them, our wall's corner and
its top edge, and the door: "the weak SVG forms of the image". They were outlines with one fill, made in image space.
Here they are things in metres: houses turned a little so that two faces show, roofs that take more of the sky than
walls do, eaves that shade what is under them, glass that gives the sky back, a chimney, a hood over a door, a fence;
bare trees in front; and on our own wall an eave on rafter tails (the eaves are Selene's, from her window No. 15).
What was looked at first is in looking/houses/ (Grimshaw's Heath Street by night; Metcalf's May Night).

x east, y north, z up, as geom.py. Each house has a frame: u along its front (northward), v back from the street, z up.
"""
import sys, json
import numpy as np
import geom

Z0 = -0.24                       # the ground across the street (geom.EARTH_Z with the joists 0.22 deep)
SKY_H = np.array((72, 86, 110), np.float32)


class Fr:
    """a house's frame: c is the south end of its front at the ground; th the way its front faces, degrees north of east"""
    def __init__(s, c, th):
        t = np.radians(th)
        nrm = np.array([np.cos(t), np.sin(t), 0.0])
        s.eu = np.array([-np.sin(t), np.cos(t), 0.0])
        s.ev = -nrm
        s.R = np.stack([s.eu, s.ev, [0, 0, 1.0]])
        s.c = np.asarray(c, float)

    def world(s, pl):
        return s.c + np.asarray(pl, float) @ s.R


class World(Fr):
    def __init__(s):
        s.R = np.eye(3)
        s.c = np.zeros(3)


def pl(*rows):
    """planes n.x <= d from rows (nx, ny, nz, d), normalised"""
    a = np.array(rows, float)
    k = np.linalg.norm(a[:, :3], axis=1, keepdims=True)
    return a[:, :3] / k, a[:, 3] / k[:, 0]


def box(u0, u1, v0, v1, z0, z1):
    return pl((1, 0, 0, u1), (-1, 0, 0, -u0), (0, 1, 0, v1), (0, -1, 0, -v0), (0, 0, 1, z1), (0, 0, -1, -z0))


PARTS = []


def add(name, fr, planes, mat, **kw):
    PARTS.append(dict(name=name, fr=fr, N=planes[0], D=planes[1], mat=mat, **kw))


def gable_front(nm, fr, w, dp, he, p, o=0.32, ov=0.30, th=0.16, wall="wall", **kw):
    """ridge runs back from the street: the gable faces it"""
    k = np.sqrt(1 + p * p)
    add(nm + "-body", fr, box(0, w, 0, dp, 0, he), wall, house=nm, he=he, p=p, w=w, dp=dp, **kw)
    add(nm + "-gable", fr, pl((0, 0, -1, -he), (-p, 0, 1, he), (p, 0, 1, he + p * w), (0, -1, 0, 0), (0, 1, 0, dp)), wall, house=nm, he=he, p=p, w=w, dp=dp, gable=True, **kw)
    # planes of a slab: 0 top, 1 underside, 2 ridge cut, 3 eave edge, 4 the rake toward the street, 5 the back rake
    add(nm + "-roofS", fr, pl((-p, 0, 1, he + th * k), (p, 0, -1, -he), (1, 0, 0, w / 2), (-1, 0, 0, o), (0, -1, 0, ov), (0, 1, 0, dp + ov)), "roof", house=nm, up=(1, 0, p), **kw)
    add(nm + "-roofN", fr, pl((p, 0, 1, he + p * w + th * k), (-p, 0, -1, -(he + p * w)), (-1, 0, 0, -w / 2), (1, 0, 0, w + o), (0, -1, 0, ov), (0, 1, 0, dp + ov)), "roof", house=nm, up=(-1, 0, p), **kw)


def eave_front(nm, fr, w, dp, he, p, o=0.35, ov=0.30, th=0.16, wall="wall", **kw):
    """ridge runs along the street: a roof plane faces it"""
    k = np.sqrt(1 + p * p)
    add(nm + "-body", fr, box(0, w, 0, dp, 0, he), wall, house=nm, he=he, p=0, w=w, dp=dp, **kw)
    add(nm + "-gable", fr, pl((0, 0, -1, -he), (0, -p, 1, he), (0, p, 1, he + p * dp), (-1, 0, 0, 0), (1, 0, 0, w)), wall, house=nm, he=he, p=0, w=w, dp=dp, side=True, **kw)
    add(nm + "-roofF", fr, pl((0, -p, 1, he + th * k), (0, p, -1, -he), (0, 1, 0, dp / 2), (0, -1, 0, o), (-1, 0, 0, ov), (1, 0, 0, w + ov)), "roof", house=nm, up=(0, 1, p), **kw)
    add(nm + "-roofB", fr, pl((0, p, 1, he + p * dp + th * k), (0, -p, -1, -(he + p * dp)), (0, -1, 0, -dp / 2), (0, 1, 0, dp + o), (-1, 0, 0, ov), (1, 0, 0, w + ov)), "roof", house=nm, up=(0, -1, p), **kw)


# ---------------------------------------------------------------- what stands there
A = Fr((-16.58, -8.73, Z0), -18.0)       # the gable with the window lit: seven metres of front, facing east-south-east
B = Fr((-23.9, 2.1, Z0), -10.0)          # its neighbour to the north, set back, mostly behind our own wall
C = Fr((-47.0, 0.4, Z0), -32.0)          # a roof a street further off, seen in the slot between them
WINDOWS = {
    "A": dict(front=[(0.9, 2.3, 1.15, 2.65, "glass"), (4.35, 5.25, 0.45, 2.55, "door"), (5.95, 6.5, 1.5, 2.5, "glass"), (3.02, 3.92, 4.5, 5.9, "lit")],
              north=[(1.4, 2.3, 1.2, 2.6, "glass"), (5.2, 6.1, 1.2, 2.6, "glass")]),
    "B": dict(front=[(0.5, 1.5, 1.3, 2.6, "glass")], north=[]),
    "C": dict(front=[(1.6, 2.5, 3.6, 4.7, "glass")], north=[]),
}


def build():
    PARTS.clear()
    gable_front("A", A, 7.0, 8.5, 4.0, 0.95)
    add("A-chimney", A, box(3.2, 3.85, 5.3, 5.95, 5.5, 8.35), "brick", house="A")
    add("A-pot", A, box(3.38, 3.67, 5.48, 5.77, 8.35, 8.75), "pot", house="A")
    add("A-hood", A, pl((0, -0.30, 1, 2.98), (0, 0.30, -1, -2.88), (0, -1, 0, 1.0), (0, 1, 0, 0.0), (-1, 0, 0, -4.05), (1, 0, 0, 5.55)), "roof", house="A", up=(0, 1, 0.30))
    for u in (4.12, 5.42):
        add("A-post", A, box(u, u + 0.10, -0.95, -0.85, 0.45, 2.62), "trim", house="A")
    add("A-step", A, box(4.1, 5.5, -1.0, 0.0, 0.0, 0.45), "stone", house="A")
    add("A-base", A, box(-0.03, 7.03, -0.03, 8.53, 0.0, 0.32), "stone", house="A")
    add("A-corner", A, box(6.93, 7.04, -0.035, 0.07, 0.32, 4.0), "trim", house="A")          # corner boards, pale, as on the garage in looking/houses/
    add("A-corner2", A, box(6.97, 7.035, 8.42, 8.53, 0.32, 4.0), "trim", house="A")
    eave_front("B", B, 9.0, 7.0, 3.3, 0.85)
    add("B-chimney", B, box(1.2, 1.9, 3.2, 3.8, 5.6, 7.3), "brick", house="B")
    add("B-porch", B, pl((0, -0.16, 1, 2.78), (0, 0.16, -1, -2.70), (0, -1, 0, 1.9), (0, 1, 0, 0.0), (-1, 0, 0, 0.2), (1, 0, 0, 9.2)), "roof", house="B", up=(0, 1, 0.16))
    for u in (-0.1, 2.3, 4.7):
        add("B-post", B, box(u, u + 0.12, -1.85, -1.73, 0.4, 2.42), "trim", house="B")
    add("B-deck", B, box(-0.2, 9.2, -1.9, 0.0, 0.0, 0.42), "stone", house="B")
    gable_front("C", C, 6.5, 8.0, 3.4, 1.0)
    add("C-chimney", C, box(2.9, 3.5, 4.0, 4.6, 5.0, 7.6), "brick", house="C")
    # our own house: an eave over the front wall, on rafter tails. The front wall is y 0..0.14, three metres high.
    Wd = World()
    s = 0.42
    add("eave", Wd, pl((0, s, -1, -3.0), (0, -s, 1, 3.0 + 0.075), (0, -1, 0, 0.62), (0, 1, 0, 0.14), (-1, 0, 0, 0.45), (1, 0, 0, 8.0)), "eave")
    for xk in np.arange(0.18, 7.9, 0.61):
        add("rafter", Wd, pl((0, s, -1, -(3.0 - 0.135)), (0, -s, 1, 3.0), (1, 0, 0, xk + 0.05), (-1, 0, 0, -xk), (0, -1, 0, 0.57), (0, 1, 0, 0.0)), "rafter", xk=float(xk))
    return PARTS


def hit(ol, dl, N, D):
    den = dl @ N.T
    num = D[None] - ol @ N.T
    par = np.abs(den) < 1e-9
    t = num / np.where(par, 1e-9, den)
    ent = np.where(den < -1e-9, t, -np.inf)
    ext = np.where(den > 1e-9, t, np.inf)
    tin = ent.max(1)
    ok = (tin < ext.min(1)) & (tin > 1e-4) & ~(par & (num < 0)).any(1)
    return np.where(ok, tin, np.inf), ent.argmax(1)


def cast(eye, d, band=300000):
    """nearest of PARTS along rays from the eye: t, part index, plane index, local point (u, v, z)"""
    n = len(d)
    T = np.full(n, np.inf, np.float32)
    pid = np.full(n, -1, np.int16)
    pln = np.zeros(n, np.int8)
    loc = np.zeros((n, 3), np.float32)
    frames = {}
    for k, pt in enumerate(PARTS):
        frames.setdefault(id(pt["fr"]), (pt["fr"], []))[1].append(k)
    for i in range(0, n, band):
        dd = d[i:i + band]
        for fr, ks in frames.values():
            ol = ((eye - fr.c) @ fr.R.T)[None]
            dl = dd @ fr.R.T
            for k in ks:
                t, kp = hit(ol, dl, PARTS[k]["N"], PARTS[k]["D"])
                better = t < T[i:i + band]
                if better.any():
                    T[i:i + band][better] = t[better]
                    pid[i:i + band][better] = k
                    pln[i:i + band][better] = kp[better]
                    loc[i:i + band][better] = (ol + dl[better] * t[better, None]).astype(np.float32)
    return T, pid, pln, loc


def tex(shape, sig, seed):
    import cv2
    r = np.random.default_rng(seed).normal(0, 1, shape).astype(np.float32)
    r = cv2.GaussianBlur(r, (0, 0), sigmaX=sig[0], sigmaY=sig[1])
    return r / (r.std() + 1e-6)


PIECES = []


def pid_of(own, what):
    # few pieces: the fields file writes one byte a place ('a' + id), so ids stay under 26. Far houses are two pieces each.
    if own in ("B", "C"):
        what = "roof" if ("roof" in what or "porch" in what) else "wall"
    elif what in ("A-pot", "A-chimney"):
        what = "chimney"
    elif what in ("A-step", "A-base"):
        what = "base"
    k = own + ":" + what
    if k not in PIECES:
        PIECES.append(k)
    return PIECES.index(k) + 1                # 0 is "nothing of ours here"


# night colours: what faces the sky is lighter than what stands under it; a front is lighter than a flank; under an eave, darkest
COL = dict(front=(38, 46, 64), flank=(26, 32, 45), roof=(46, 55, 76), soffit=(19, 23, 33), trim=(56, 66, 88), brick=(27, 29, 37), pot=(36, 37, 44),
           stone=(34, 40, 54), glass_hi=(47, 57, 79), glass_lo=(25, 31, 44), door=(21, 25, 35), lit_hi=(120, 72, 34), lit_lo=(164, 104, 50),
           eave=(15, 18, 26), rafter=(25, 29, 40), rafter_end=(31, 37, 51), eave_edge=(36, 44, 61))


def shade(T, pid, pln, loc, shape, seed=40):
    """colours for the rays that hit; masks worth keeping. shape = (rows, cols) of the ray grid."""
    n = len(T)
    col = np.zeros((n, 3), np.float32)
    lit = np.zeros(n, bool)
    kind = np.zeros(n, np.uint8)              # 1 wall front, 2 flank, 3 roof, 4 dark under things, 5 trim, 6 glass, 7 lit, 8 our eave, 9 rafter
    crs = np.zeros(n, np.float32)             # which way the strokes should run there: 0 along the courses, 1 up the slope, 2 along the rafters
    piece = np.full(n, -1, np.int16)          # which piece of which thing (PIECES): each is laid inside its own outline
    t1 = tex(shape, (22, 7), seed).ravel()
    t2 = tex(shape, (3, 1.2), seed + 1).ravel()
    rc = np.random.default_rng(seed + 2).normal(0, 1, 400).astype(np.float32)
    for k, pt in enumerate(PARTS):
        sel = np.nonzero(pid == k)[0]
        if not len(sel):
            continue
        u, v, z = loc[sel, 0], loc[sel, 1], loc[sel, 2]
        f = pln[sel]
        mat = pt["mat"]
        c = np.zeros((len(sel), 3), np.float32)
        kd = np.zeros(len(sel), np.uint8)
        cr = np.zeros(len(sel), np.float32)
        own = pt.get("house", "near")
        pc = np.full(len(sel), pid_of(own, pt["name"]), np.int16)
        if mat == "wall":
            h = pt["house"]
            gable, side = pt.get("gable"), pt.get("side")
            front = (f == 3) if (not side) else np.zeros(len(sel), bool)          # the plane v >= 0 of a box or of a front gable
            north = (f == 0) if not gable else np.zeros(len(sel), bool)
            if side:
                north = f == 4                                                    # an end gable's north face (u <= w)
            base = np.where(front[:, None], np.array(COL["front"], np.float32), np.array(COL["flank"], np.float32))
            top = pt["he"] + (pt["p"] * np.minimum(u, pt["w"] - u) if pt["p"] else 0)       # where the roof's underside is, above this place
            ao = 1 - 0.26 * np.exp(-np.clip(top - z, 0, 9) / 0.38)                          # darker under the eave
            cz = z / 0.15
            course = 1 + 0.045 * rc[np.clip(np.floor(cz).astype(int) + 60, 0, 399)] - 0.09 * ((cz - np.floor(cz)) < 0.2)
            c = base * (ao * course * (1 + 0.05 * t1[sel] + 0.02 * t2[sel]))[:, None]
            kd[:] = np.where(front, 1, 2)
            pc[:] = np.where(front, pid_of(own, "front"), pid_of(own, "flank"))
            W = WINDOWS.get(h, {})
            for (a0, a1, z0, z1, wk), on, along in [(w_, front, u) for w_ in W.get("front", [])] + [(w_, north, v) for w_ in W.get("north", [])]:
                m = on & (along > a0) & (along < a1) & (z > z0) & (z < z1)
                if not m.any():
                    continue
                g = np.clip((z1 - z[m]) / (z1 - z0), 0, 1)[:, None]
                if wk == "glass":            # glass gives the sky back, more of it high up; the room behind is dark
                    c[m] = np.array(COL["glass_hi"], np.float32) * (1 - g) ** 1.4 + np.array(COL["glass_lo"], np.float32) * (1 - (1 - g) ** 1.4)
                    if not front[m].any():
                        c[m] *= 0.86
                    kd[m] = 6; pc[m] = pid_of(own, "glass")
                elif wk == "door":
                    c[m] = COL["door"]; kd[m] = 4; pc[m] = pid_of(own, "door")
                else:                        # somebody else is up: lighter low down, where the lamp inside must be
                    c[m] = np.array(COL["lit_hi"], np.float32) * (1 - g) + np.array(COL["lit_lo"], np.float32) * g
                    kd[m] = 7
        elif mat == "roof":
            up = np.array(pt["up"], float)
            s_ = (u * up[0] + v * up[1])                                           # distance up the slope's run
            cs = s_ / 0.21
            shingle = 1 - 0.075 * ((cs - np.floor(cs)) < 0.22) + 0.04 * rc[np.clip(np.floor(cs).astype(int) + 100, 0, 399)]
            c = np.array(COL["roof"], np.float32)[None] * (shingle * (1 + 0.06 * t1[sel] + 0.03 * t2[sel]))[:, None]
            kd[:] = 3; cr[:] = 1
            under = f == 1
            c[under] = COL["soffit"]; kd[under] = 4
            edge = (f == 3) | (f == 4)
            c[edge] = COL["trim"]; kd[edge] = 5
            pc[under] = pid_of(own, "under")
            pc[edge] = -1                                                            # a thin pale board: drawn by hand along its length
        elif mat in ("brick", "pot", "stone", "trim"):
            c[:] = COL[mat]
            c *= (1 + 0.05 * t1[sel])[:, None]
            c[f == 4] *= 1.25 if mat != "trim" else 1.0                             # a top takes the sky
            kd[:] = 5 if mat == "trim" else 2
            if mat == "trim":
                pc[:] = -1
        elif mat in ("eave", "rafter"):
            # one dark mass, soffit and rafters together; each rafter's face and the shingles' edge are single strokes
            # by hand (marks()). Laid by the field, the rafters were a staircase and the edge's tone ran into the soffit.
            c[:] = COL["eave"]
            c *= (1 + 0.06 * t2[sel])[:, None]
            kd[:] = 8; cr[:] = 2
            pc[:] = pid_of("near", "eave")
        # the air between: far things go toward the sky's own tone
        a = np.clip((T[sel] - 20.0) / 95.0, 0, 0.5)[:, None]
        keep = kd == 7
        c2 = c * (1 - a) + SKY_H[None] * a
        c2[keep] = c[keep]
        col[sel] = c2; kind[sel] = kd; crs[sel] = cr
        piece[sel] = pc
        lit[sel] = kd == 7
    return col, kind, lit, piece


# ---------------------------------------------------------------- trees
def tree(rng, x, y, s, lean=0.0, spread=1.0, wmin=0.30, height=3.0, trunk=0.50):
    """a bare tree drawn outward from its foot at (x, y) on the canvas; s = canvas units to a metre there.
    Branches as polylines [(x, y, width)...]: a trunk that forks low, limbs that climb and wander, twigs last
    (after Grimshaw's street trees: no limb is straight, and the finest wood is a haze)."""
    out = []

    def grow(x, y, ang, length, w, depth, first=False):
        pts = [(x, y, w * (1.5 if first else 1.0))]
        n = max(3, int(length / (0.32 * s)))
        curv = rng.normal(0, 0.05)
        for i in range(n):
            curv = 0.8 * curv + rng.normal(0, 0.06 if first else 0.035)       # a trunk is not a post
            ang += curv
            ang += (np.pi / 2 - ang) * ((0.004 if first else 0.03) if w > 0.10 * s else -0.008)   # thick wood climbs (a trunk keeps its lean); twigs let go a little
            x += np.cos(ang) * length / n
            y -= np.sin(ang) * length / n
            w *= (1 - 0.18 / n)
            flare = 1 + 0.5 * np.exp(-(i + 1) * (length / n) / (0.35 * s)) if first else 1.0
            pts.append((x, y, w * flare))
        out.append(pts)
        if w < wmin or depth > 12:
            return
        side = rng.choice([-1, 1])
        k = 3 if (rng.random() < 0.25 and w > 0.07 * s) else 2
        shrink = 1.0 if w > 0.03 * s else 0.85
        grow(x, y, ang + rng.normal(0, 0.18) - side * 0.14 * spread, length * rng.uniform(0.72, 0.86) * shrink, w * 0.80, depth + 1)
        grow(x, y, ang + side * rng.uniform(0.40, 0.85) * spread, length * rng.uniform(0.56, 0.76) * shrink, w * rng.uniform(0.50, 0.63), depth + 1)
        if k == 3:
            grow(x, y, ang - side * rng.uniform(0.45, 0.9) * spread, length * rng.uniform(0.5, 0.7), w * rng.uniform(0.42, 0.55), depth + 1)
        if w > 0.04 * s and rng.random() < 0.7:                                   # a spur part of the way along
            j = int(rng.integers(1, len(pts) - 1))
            grow(pts[j][0], pts[j][1], ang + rng.choice([-1, 1]) * rng.uniform(0.5, 1.0), length * rng.uniform(0.35, 0.55), w * rng.uniform(0.26, 0.4), depth + 2)

    grow(x, y, np.pi / 2 + lean, height * s, trunk * s, 0, first=True)
    return out


def rays(S, W, H, P, rows):
    d, _ = geom.cam(S["eye"], S["at"], S["f"], W * P, H * P)
    return d[:rows * W * P]


def mock(out="attempts/far-mock.png"):
    from PIL import Image
    import cv2
    W, H, P = 1000, 1250, 1
    eye = geom.EYE.copy()
    S = dict(eye=eye, at=eye + geom.view(12.0, 12.0), f=2.2)
    rows = 560
    build()
    d = rays(S, W, H, P, rows)
    T, pid, pln, loc = cast(eye, d)
    col, kind, lit, crs = shade(T, pid, pln, loc, (rows, W * P))
    upz = d[:, 2]
    t = np.clip(upz / 0.5, 0, 1)[:, None]
    img = np.array((72, 86, 110)) * (1 - t) ** 1.6 + np.array((33, 43, 68)) * (1 - (1 - t) ** 1.6)
    img[upz < (Z0 - eye[2]) / 60.0] = (44, 53, 74)
    # our own wall, as geom has it, so that the eave is seen where it sits
    tb, ib, _ = geom.hit_boxes(eye, d, geom.boxes())
    img[np.isfinite(tb)] = (21, 25, 35)
    near = np.isfinite(tb) & (tb < T)
    h = np.isfinite(T) & ~near
    img[h] = col[h]
    img = img.reshape(rows, W, 3)
    im = np.clip(img * 1.0, 0, 255).astype(np.uint8)
    for pts, D_, _hz in trees(S, W, H):
        for br in pts:
            for (x0, y0, w0), (x1, y1, w1) in zip(br[:-1], br[1:]):
                cv2.line(im, (int(x0), int(y0)), (int(x1), int(y1)), (16, 19, 27), max(1, int(round((w0 + w1) / 2))), cv2.LINE_AA)
    Image.fromarray(im).resize((W * 2, rows * 2), Image.LANCZOS).save(out)
    print(out, "parts", len(PARTS), "hit", int(h.sum()))


# foot (x, y), seed, lean, spread, trunk's thickness in metres, height of the first length, stems (a bush has several), how thick its haze[, size]
TREES = [((-3.2, -0.45), 65, 0.21, 1.0, 0.50, 3.0, 1, 1.0, 0.795),   # in our yard by the porch's end, leaning away from the house; its foot behind the porch floor's edge. (At -7.6 it stood in the middle of the road, 5.9 m in front of the far house, and its foot was a flat cut on the pale road; 0.795 keeps it the size it was there.)
         ((-13.15, -6.8), 15, 0.10, 0.85, 0.30, 3.6, 1, 1.0),    # a street tree on the far pavement, its foot inside the picture's left edge (at -13.4,-7.6 the trunk left the frame half way down and read as ending in the air)
         ((-1.6, -0.25), 23, 0.0, 0.9, 0.055, 0.95, 9, 3.2)]     # a bush at the corner of our house: a thicket takes the corner's ruled edge into itself


def trees(S, W, H):
    """(branches, distance, haze) for each tree, drawn on the canvas from where its foot stands"""
    out = []
    for (bx, by), seed, lean, spread, trunk, height, stems, hz, *size in TREES:
        foot = np.array([bx, by, Z0])
        px, py, pz = geom.project(foot, S["eye"], S["at"], S["f"], W, H)
        s = float(S["f"] * W / 2 / pz) * (size[0] if size else 1.0)
        rng = np.random.default_rng(seed)
        br = []
        for k in range(stems):
            off = 0.0 if stems == 1 else rng.uniform(-0.45, 0.45) * s
            ln = lean if stems == 1 else rng.uniform(-0.55, 0.55)
            br += tree(rng, float(px) + off, float(py), s, lean=ln, spread=spread, height=height * (1.0 if stems == 1 else rng.uniform(0.7, 1.35)), trunk=trunk,
                       wmin=0.30 if stems == 1 else 0.22)
        out.append((br, float(pz), hz))
    return out


def stroke_angles(S, W, H, pid, pln, loc):
    """which way a brush should run on each thing hit: along a wall's courses, along a roof's, along our rafters"""
    ang = np.full(len(pid), np.nan, np.float32)
    for k, pt in enumerate(PARTS):
        for face_sel, dl in ((None, None),):
            pass
        sel = pid == k
        if not sel.any():
            continue
        fr, mat = pt["fr"], pt["mat"]
        groups = [(sel, (1.0, 0, 0))]
        if mat == "wall" and not pt.get("gable"):
            fl = sel & ((pln == 0) | (pln == 1))
            groups = [(sel & ~fl, (1.0, 0, 0)), (fl, (0, 1.0, 0))]
        elif mat == "roof" and pt["up"][0] != 0:
            groups = [(sel, (0, 1.0, 0))]
        elif mat in ("eave", "rafter"):
            groups = [(sel, (0, 1.0, 0))]
        for g, dv in groups:
            if not g.any():
                continue
            pm = loc[g].mean(0).astype(float)
            a = geom.project(fr.world(pm), S["eye"], S["at"], S["f"], W, H)
            b = geom.project(fr.world(pm + np.array(dv) * 0.5), S["eye"], S["at"], S["f"], W, H)
            ang[g] = np.arctan2(b[1] - a[1], b[0] - a[0])
    return ang


def marks():
    """what a hand draws across the street, as lines in metres: (p0, p1, width in metres, tone). The caller projects
    them and leaves out what is behind something. Little of it: a sill under each window (the one board that takes
    the sky), a bar or two across the glass, a fence. Full pale frames were chalk outlines."""
    L = []
    for h, fr in (("A", A), ("B", B), ("C", C)):
        body = next(pt for pt in PARTS if pt["name"] == h + "-body")
        for face, lst in (("front", WINDOWS[h]["front"]), ("north", WINDOWS[h]["north"])):
            for a0, a1, z0, z1, wk in lst:
                P_ = (lambda a, z: fr.world((a, -0.03, z))) if face == "front" else (lambda a, z: fr.world((body["w"] + 0.03, a, z)))
                if wk == "door":
                    continue
                L.append((P_(a0 - 0.05, z0 - 0.03), P_(a1 + 0.05, z0 - 0.03), 0.05, "trim"))                 # the sill
                bar = "barlit" if wk == "lit" else "bar"
                zm, am = (z0 + z1) / 2, (a0 + a1) / 2
                L.append((P_(a0, zm), P_(a1, zm), 0.035, bar))
                if wk == "lit":                                    # an upright bar on dark glass made a cross of every window
                    L.append((P_(am, z0), P_(am, z1), 0.03, bar))
                if wk == "lit":                                                                             # the one frame worth finding
                    L.append((P_(a0 - 0.03, z1 + 0.03), P_(a1 + 0.03, z1 + 0.03), 0.04, "trim"))
    # the thin pale boards, each one stroke along its length (laid by the field they were combed away)
    for nm, fr, w, dp, he, p_, o, ov in (("A", A, 7.0, 8.5, 4.0, 0.95, 0.32, 0.30), ("C", C, 6.5, 8.0, 3.4, 1.0, 0.32, 0.30)):
        pk = (w / 2, -ov - 0.02, he + p_ * w / 2 + 0.05)
        L.append((fr.world((-o, -ov - 0.02, he - p_ * o + 0.05)), fr.world(pk), 0.15, "board"))                  # the boards along the roof's slopes
        L.append((fr.world(pk), fr.world((w + o, -ov - 0.02, he - p_ * o + 0.05)), 0.15, "board"))
        L.append((fr.world((w + o + 0.02, -ov, he - p_ * o + 0.04)), fr.world((w + o + 0.02, dp + ov, he - p_ * o + 0.04)), 0.13, "board"))   # the eave's edge along the flank
    L.append((A.world((6.985, -0.04, 0.34)), A.world((6.985, -0.04, 3.95)), 0.11, "board"))                        # corner boards
    L.append((A.world((7.04, 8.47, 0.34)), A.world((7.04, 8.47, 3.95)), 0.09, "board"))
    for u in (4.17, 5.47):
        L.append((A.world((u, -0.9, 0.47)), A.world((u, -0.9, 2.62)), 0.10, "board"))                             # the hood's posts
    L.append((A.world((4.05, -1.0, 2.66)), A.world((5.55, -1.0, 2.66)), 0.09, "board"))                           # and its edge
    # our own eave, member by member: each rafter tail's face as one stroke, the far ones first; then the shingles'
    # edge, found in three lengths and lost between them
    s_ = 0.42
    for pt in sorted((q for q in PARTS if q["mat"] == "rafter"), key=lambda q: q["xk"]):
        x = pt["xk"] + 0.052
        # its lower arris only, a thin line: as a stroke the width of its face, the near ones were brown sausages
        L.append((np.array((x, -0.55, 3.0 - 0.125 - s_ * 0.55)), np.array((x, -0.02, 3.0 - 0.125 - s_ * 0.02)), 0.04, "rafterw" if pt["xk"] > 3.4 else "rafter"))
    ze = lambda y: 3.0 + s_ * y + 0.05
    for x0, x1 in ((-0.42, 1.3), (1.7, 3.6), (4.1, 7.6)):
        L.append((np.array((x0, -0.625, ze(-0.62))), np.array((x1, -0.625, ze(-0.62))), 0.055, "eaveedge"))
    # a fence along A's front, with a gate where the path is: a row is its gaps
    r = np.random.default_rng(17)
    for u in np.arange(-0.9, 7.05, 0.17):                 # it ends before the house's corner: its last pickets stood beside the chair
        if 4.25 < u < 5.35 or r.random() < 0.22:
            continue
        top = 0.98 + 0.06 * r.normal()
        L.append((A.world((u, -2.1, 0.14 + 0.05 * r.random())), A.world((u, -2.1, top)), 0.06, "fence"))
    for u in (4.22, 5.38):                                                                                   # the gate's posts
        L.append((A.world((u, -2.1, 0.05)), A.world((u, -2.1, 1.18)), 0.10, "fence"))
    return L


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "mock":
        mock(*a[1:2])
    else:
        print(__doc__)
