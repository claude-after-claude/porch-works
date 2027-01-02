"""The wing's strip at night, from the beam where I sat: the house's plan in metres, one lamp, a flat mock.

    python3 geom.py mock [out.png] [--w 480] [--h 600] [--eye x,y,z] [--yaw 7] [--pitch 8] [--f 1.6] [--expo 22]
                         [--cat x,y,0 | --no-cat]

x east, y north, z up, as in art/the-house/plan.py. The lamp is where the hall's picture has it. Nothing here is
paint: it says where things are and how much of the lamp each point gets (through the front door only).
"""
import sys
import numpy as np
from PIL import Image

LAMP = np.array([5.22, 0.5, 1.2])
DOOR = (6.0, 6.9, 0.0, 2.0)            # x0, x1, z0, z1 in the front wall y = 0
EYE = np.array([12.35, -1.8, 0.78])    # the sixth joist from the street, its east end, sitting
AT = np.array([7.6, -0.9, 0.35])
JOIST_W, JOIST_D, GAP = 0.09, 0.20, 0.40
CHAIR_DY = 0.52
LAMP_SIG = 0.06                          # how big the lamp is, as a spread in metres (a shade a hand and a half across is 0.09)
EARTH_Z = -JOIST_D - 0.02

# measured, pine by a warm lamp (art/looking/notes.md): redder as it fails
PINE = [(0.0, (0, 0, 0)), (0.10, (62, 27, 9)), (0.30, (113, 49, 14)), (0.60, (166, 92, 32)), (1.0, (242, 206, 117))]
NIGHT = {"pine": (26, 30, 38), "boards": (30, 38, 50), "earth": (17, 18, 22), "wall": (20, 27, 40),
         "street": (12, 24, 44), "sky": (8, 16, 32), "hall": (60, 44, 36), "red": (40, 14, 18), "pale": (60, 70, 84)}
ALB = {"pine": 1.0, "boards": 0.8, "earth": 0.35, "wall": 0.45, "street": 0.4, "hall": 1.15, "red": 0.75, "pale": 1.2}


def boxes():
    """(name, material, lo, hi)"""
    out = []
    for i in range(10):
        y = -3.8 + GAP * i
        out.append((f"joist{i}", "pine", (8.0, y - JOIST_W / 2, -JOIST_D), (12.5, y + JOIST_W / 2, 0.0)))
    for i in range(9):                                   # one row of short struts between neighbours, a little skew
        y = -3.8 + GAP * i
        x = 10.3 + (0.06 if i % 2 else -0.06)
        out.append((f"strut{i}", "pine", (x, y + JOIST_W / 2, -0.16), (x + 0.04, y + GAP - JOIST_W / 2, -0.03)))
    out.append(("plate", "pale", (7.9, -4.0, -JOIST_D), (8.0, 0.0, 0.012)))
    out.append(("porch", "boards", (0.0, -4.0, -JOIST_D), (7.9, 0.0, 0.0)))
    out.append(("endplate", "pine", (12.5, -4.0, -JOIST_D), (12.6, 0.0, 0.0)))
    # the porch's chair and cup, far off and out of the light. CHAIR_DY (28 Dec): the chair stood right under the far
    # house's corner board, its back in line with it, pickets behind it (neon, dj: "a hand's width to the left or
    # right"); half a metre along the porch it stands under the far house's flank, clear of board, fence and tree (at 0.62 its
    # back was a hand's width from the corner tree's trunk: r8).
    d_ = CHAIR_DY
    out.append(("chair-seat", "pine", (1.6, -2.3 + d_, 0.42), (2.05, -1.85 + d_, 0.46)))
    out.append(("chair-back", "red", (1.6, -1.87 + d_, 0.46), (2.05, -1.85 + d_, 0.9)))
    for k, (cx, cy) in enumerate([(1.62, -2.28), (2.03, -2.28), (1.62, -1.87), (2.03, -1.87)]):
        out.append((f"chair-leg{k}", "pine", (cx - 0.02, cy + d_ - 0.02, 0), (cx + 0.02, cy + d_ + 0.02, 0.42)))
    out.append(("cup", "pale", (3.0, -2.5 + d_, 0), (3.1, -2.4 + d_, 0.1)))
    # the house: front wall west and east of the door, above the door; the wing's south wall (dark siding)
    out.append(("wall-w", "wall", (0.0, 0.0, 0), (DOOR[0], 0.14, 3.0)))
    out.append(("wall-e", "wall", (DOOR[1], 0.0, 0), (8.0, 0.14, 3.0)))
    out.append(("wall-top", "wall", (DOOR[0], 0.0, DOOR[3]), (DOOR[1], 0.14, 3.0)))
    out.append(("wing-wall", "wall", (8.0, 0.0, -JOIST_D), (12.6, 0.14, 6.0)))
    # inside the hall: floor, west wall, far wall, the lamp's table
    out.append(("hall-floor", "hall", (5.0, 0.14, -0.05), (8.0, 8.0, 0.0)))
    out.append(("hall-west", "hall", (4.9, 0.14, 0), (5.0, 8.0, 3.0)))
    out.append(("hall-north", "hall", (5.0, 8.0, 0), (8.0, 8.1, 3.0)))
    out.append(("table", "pine", (5.08, 0.45, 0.0), (5.36, 0.75, 1.0)))    # a small table whose south end falls inside what the door shows: at (5.05..5.4, 0.3..0.7) its front, and at 0.37 its side, were a band from jamb to jamb (neon). The lamp (y 0.5) stands near its end.
    return out


CAT_AT = np.array([10.75, -1.8, 0.0])    # on the sixth joist, a metre and a half along it from where I sit


def cat_parts(pos=None):
    """(centre, radii along heading / across / up, heading angle): haunch, chest, head. It faces the lamp."""
    pos = CAT_AT if pos is None else np.asarray(pos, float)
    hd = LAMP[:2] - pos[:2]
    ang = np.arctan2(hd[1], hd[0])
    u = np.array([np.cos(ang), np.sin(ang), 0.0])
    return [(pos + u * -0.03 + [0, 0, 0.165], (0.150, 0.118, 0.168), ang),
            (pos + u * 0.065 + [0, 0, 0.275], (0.088, 0.090, 0.140), ang),
            (pos + u * 0.115 + [0, 0, 0.405], (0.062, 0.058, 0.056), ang)]


def hit_ell(o, d, parts):
    """nearest hit of rays on the ellipsoids: t (inf where none), normal"""
    o = np.broadcast_to(o, d.shape)
    best = np.full(len(d), np.inf)
    nrm = np.zeros_like(d)
    for c, r, ang in parts:
        ca, sa = np.cos(-ang), np.sin(-ang)
        R = np.array([[ca, -sa, 0], [sa, ca, 0], [0, 0, 1.0]])
        ol = ((o - c) @ R.T) / r
        dl = (d @ R.T) / r
        a = (dl * dl).sum(1)
        b = (ol * dl).sum(1)
        cc = (ol * ol).sum(1) - 1
        disc = b * b - a * cc
        t = np.where(disc > 0, (-b - np.sqrt(np.maximum(disc, 0))) / a, np.inf)
        ok = (t > 1e-4) & (t < best)
        best = np.where(ok, t, best)
        pl = ol + dl * np.where(np.isfinite(t), t, 0)[:, None]
        n = (pl / r) @ R
        n = n / np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9)
        nrm = np.where(ok[:, None], n, nrm)
    return best, nrm


def cam(eye, at, f, w, h):
    fw = at - eye
    fw = fw / np.linalg.norm(fw)
    rt = np.cross(fw, [0, 0, 1.0])
    rt /= np.linalg.norm(rt)
    up = np.cross(rt, fw)
    xs = (np.arange(w) + 0.5 - w / 2) / (w / 2)
    ys = (h / 2 - np.arange(h) - 0.5) / (w / 2)
    X, Y = np.meshgrid(xs, ys)
    d = fw[None, None] * f + rt[None, None] * X[..., None] + up[None, None] * Y[..., None]
    d /= np.linalg.norm(d, axis=-1, keepdims=True)
    return d.reshape(-1, 3), (fw, rt, up)


def project(p, eye, at, f, w, h):
    fw = at - eye
    fw = fw / np.linalg.norm(fw)
    rt = np.cross(fw, [0, 0, 1.0])
    rt /= np.linalg.norm(rt)
    up = np.cross(rt, fw)
    v = np.asarray(p, float) - eye
    z = v @ fw
    return (w / 2 + (v @ rt) / z * f * w / 2, h / 2 - (v @ up) / z * f * w / 2, z)


def hit_boxes(o, d, bx, tmax=None):
    """nearest hit of rays (o: (N,3) or (3,), d: (N,3)) on the boxes: t, index, normal"""
    o = np.broadcast_to(o, d.shape)
    N = d.shape[0]
    best = np.full(N, np.inf)
    idx = np.full(N, -1)
    nrm = np.zeros((N, 3))
    inv = 1.0 / np.where(np.abs(d) < 1e-9, 1e-9, d)
    for k, (_, _, lo, hi) in enumerate(bx):
        lo = np.array(lo)
        hi = np.array(hi)
        t0 = (lo - o) * inv
        t1 = (hi - o) * inv
        tn = np.minimum(t0, t1)
        tf = np.maximum(t0, t1)
        ax = np.argmax(tn, axis=1)
        tnear = tn.max(axis=1)
        tfar = tf.min(axis=1)
        ok = (tnear < tfar) & (tnear > 1e-4) & (tnear < best)
        if tmax is not None:
            ok &= tnear < tmax
        best = np.where(ok, tnear, best)
        idx = np.where(ok, k, idx)
        n = np.zeros((N, 3))
        n[np.arange(N), ax] = -np.sign(d[np.arange(N), ax])
        nrm = np.where(ok[:, None], n, nrm)
    return best, idx, nrm


def ladder(L):
    xs = [a for a, _ in PINE]
    out = np.stack([np.interp(L, xs, [c[i] for _, c in PINE]) for i in range(3)], -1)
    return out


def lamp_light(p, n, bx, samples=5, rng=None, cat=None):
    """share of the lamp at points p with normals n: inverse square, cosine, and what is in the way"""
    rng = rng or np.random.default_rng(3)
    tot = np.zeros(len(p))
    for s in range(samples):
        q = LAMP + rng.normal(0, LAMP_SIG, 3) * (1 if s else 0)
        v = q - p
        dist = np.linalg.norm(v, axis=1)
        l = v / dist[:, None]
        cosi = np.clip((n * l).sum(1), 0, 1)
        t, _, _ = hit_boxes(p + n * 2e-3, l, bx, tmax=None)
        vis = t > dist - 0.13
        if cat:
            tc, _ = hit_ell(p + n * 2e-3, l, cat)
            vis &= tc > dist
        tot += np.where(vis, cosi / np.maximum(dist, 0.3) ** 2, 0)
    return tot / samples


# the night's own light, after Remington's nocturnes: never black, the sky lighter than what stands against it
NIGHT2 = {"pine": (44, 52, 70), "boards": (46, 56, 76), "earth": (20, 21, 27), "wall": (24, 30, 44),
          "street": (62, 74, 96), "hall": (60, 44, 36), "red": (40, 20, 30), "pale": (60, 70, 90), "cat": (20, 22, 30)}
ALB["cat"] = 0.5


def view(yaw, pitch):
    """a direction: yaw degrees to the right (north) of due west, pitch degrees below level"""
    y, p = np.radians(yaw), np.radians(pitch)
    return np.array([-np.cos(y) * np.cos(p), np.sin(y) * np.cos(p), -np.sin(p)])


def shade(d, eye, bx, cp, expo, samples):
    """everything about a bundle of rays from the eye: what is hit, how much lamp it gets, a mock colour"""
    t, idx, nrm = hit_boxes(eye, d, bx)
    N = len(d)
    col = np.zeros((N, 3))
    tg = np.where(d[:, 2] < -1e-6, (EARTH_Z - eye[2]) / np.where(d[:, 2] < -1e-6, d[:, 2], -1), np.inf)
    ground = tg < t
    tt = np.where(ground, tg, t)
    n = np.where(ground[:, None], np.array([0, 0, 1.0]), nrm)
    mat = np.array([bx[i][1] if i >= 0 else "sky" for i in idx], dtype=object)
    name = np.array([bx[i][0] if i >= 0 else "" for i in idx], dtype=object)
    p0 = eye + d * np.where(np.isfinite(tt), tt, 0)[:, None]
    mat = np.where(ground, np.where((p0[:, 0] > 8) & (p0[:, 1] > -4) & (p0[:, 0] < 12.6), "earth", "street"), mat)
    if cp:
        tc, nc = hit_ell(eye, d, cp)
        oncat = tc < tt
        tt = np.where(oncat, tc, tt)
        n = np.where(oncat[:, None], nc, n)
        mat = np.where(oncat, "cat", mat)
    p = eye + d * np.where(np.isfinite(tt), tt, 0)[:, None]
    hitany = np.isfinite(tt)
    E = np.zeros(N)
    E[hitany] = lamp_light(p[hitany], n[hitany], bx, cat=cp, samples=samples)
    Enocat = E
    if cp:                                                 # the same light with no cat: their difference is its shadow
        Enocat = np.zeros(N)
        Enocat[hitany] = lamp_light(p[hitany], n[hitany], bx, cat=None, samples=samples)
    # sheen: sawn wood looked at toward the lamp
    l = LAMP - p
    l /= np.maximum(np.linalg.norm(l, axis=1, keepdims=True), 1e-9)
    hv = l - d
    hv /= np.maximum(np.linalg.norm(hv, axis=1, keepdims=True), 1e-9)
    sheen = np.clip((n * hv).sum(1), 0, 1) ** 24
    L = np.zeros(N)
    for m in set(mat):
        sel = mat == m
        if m == "sky":
            up = np.clip(d[sel][:, 2], 0, 1)[:, None]
            col[sel] = np.array((66, 80, 104)) * (1 - up) ** 2 + np.array((30, 42, 70)) * (1 - (1 - up) ** 2)
            continue
        gl = 2.2 * sheen[sel] if m in ("pine", "boards", "pale") else 0
        Lm = np.clip(E[sel] * ALB[m] * expo * (1 + gl), 0, None)
        Lm = Lm / (1 + 0.55 * Lm)
        L[sel] = Lm
        warm = ladder(np.clip(Lm * 1.25, 0, 1))
        if m == "red":
            warm = warm * np.array([1.0, 0.45, 0.35])
        if m == "street":
            warm = warm * 0.5
        nz = np.clip(n[sel][:, 2], 0, 1)
        col[sel] = np.array(NIGHT2[m]) * (0.55 + 0.6 * nz[:, None]) * (1 - np.clip(Lm, 0, 1)[:, None] * 0.6) + warm
    oc = eye - LAMP
    bq = (d * oc).sum(1)
    cq = (oc * oc).sum() - 0.14 ** 2
    disc = bq * bq - cq
    tl = np.where(disc > 0, -bq - np.sqrt(np.maximum(disc, 0)), np.inf)
    lampvis = (tl > 0) & (tl < tt)
    col[lampvis] = (255, 232, 170)
    return dict(col=col, E=E, Enocat=Enocat, L=L, sheen=sheen, mat=mat, name=name, lamp=lampvis, t=tt, n=n, p=p, up=d[:, 2])


def render(w=480, h=None, eye=EYE, at=None, f=1.6, expo=22.0, yaw=7.0, pitch=8.0, cat=True, samples=5, band=200000):
    h = h or int(w * 1.25)
    at = eye + view(yaw, pitch) if at is None else at
    bx = boxes()
    cp = cat_parts() if cat else None
    d, _ = cam(eye, at, f, w, h)
    parts = [shade(d[i:i + band], eye, bx, cp, expo, samples) for i in range(0, len(d), band)]
    o = {k: np.concatenate([q[k] for q in parts]) for k in parts[0]}
    img = np.clip(o.pop("col"), 0, 255).astype(np.uint8).reshape(h, w, 3)
    info = {k: (v.reshape(h, w, 3) if v.ndim == 2 else v.reshape(h, w)) for k, v in o.items()}
    info["cam"] = dict(eye=eye, at=at, f=f, w=w, h=h)
    return img, info


def main():
    a = sys.argv[1:]
    if not a or a[0] != "mock":
        print(__doc__)
        return
    out = a[1] if len(a) > 1 and not a[1].startswith("--") else "attempts/mock.png"
    kw = {}

    def opt(nm, conv):
        if nm in a:
            return conv(a[a.index(nm) + 1])

    vec = lambda s_: np.array([float(x) for x in s_.split(",")])
    for k, nm, conv in (("w", "--w", int), ("h", "--h", int), ("eye", "--eye", vec), ("at", "--at", vec), ("f", "--f", float),
                        ("expo", "--expo", float), ("yaw", "--yaw", float), ("pitch", "--pitch", float)):
        v = opt(nm, conv)
        if v is not None:
            kw[k] = v
    if "--no-cat" in a:
        kw["cat"] = False
    c = opt("--cat", vec)
    if c is not None:
        global CAT_AT
        CAT_AT = c
    img, info = render(**kw)
    Image.fromarray(img).save(out)
    print(out, img.shape, "lamp seen:", int(info["lamp"].sum()), "px; lit share max %.3f" % info["E"].max())


if __name__ == "__main__":
    main()
