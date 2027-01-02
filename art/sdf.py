#!/usr/bin/env python3
"""Figures and cloth built in space as signed distance fields, and lit; then measured like a photograph.

First used for art/from-looking/both-chairs (19 Dec 2026). The capsule mannequin of "the other chair" gave pose, overlaps
and light, and no cloth: a tube has one outline and the light leaves it along one line. Here every thing is a GROUP of
simple solids joined with a smooth union, so a fold is a thin tube sunk into a sleeve and comes out as a soft ridge; a
sleeve is fatter than its arm and hangs below it; a coat can be hollow, with a collar and cuffs you can see into.

    V = Volume(lo, hi, h=0.005)                    # a box of space, sampled every 5 mm
    g = Group("him.shirt", k=0.012)                # k: how softly its parts run into each other (metres)
    g.add(capsule(a, ra, b, rb)); g.add(*tube(points, radii)); g.cut(capsule(...))    # cut: carve away (a cuff's mouth)
    V.put(g)                                        # groups meet each other with a crisp edge
    cam = Camera(E, T, F, W, H, PY)
    R = render(cam, [V, ...], res=1.5)              # per pixel: which group, where, which way the surface faces
    lit = irradiance(R.p, R.n, lights, [V, ...])    # from area lights (lists of points with a facing), with cast shadows

What comes out is an image of tone and a map of which group is where; `art/masses.py` measures those as it would a
photograph (the painting's own tones.py makes a Photo of the tone image and takes outlines from the map).

Needs numpy and scipy:  uv run --no-project --with numpy --with scipy --with pillow python ...
"""
import numpy as np
from scipy.ndimage import map_coordinates

BIG = np.float32(1.0)
F32 = np.float32


def v3(p): return np.asarray(p, F32)


# ---------------------------------------------------------------- solids: each is (lo, hi, dist(X, Y, Z))
def capsule(a, ra, b, rb=None):
    """a rod from a to b with a round end of radius ra at a and rb at b"""
    a, b = v3(a), v3(b); rb = ra if rb is None else rb; ba = b - a; bb = float(ba @ ba) + 1e-12
    rm = max(ra, rb)
    def dist(X, Y, Z):
        px, py, pz = X - a[0], Y - a[1], Z - a[2]
        t = np.clip((px * ba[0] + py * ba[1] + pz * ba[2]) / bb, 0, 1)
        return np.sqrt((px - ba[0] * t) ** 2 + (py - ba[1] * t) ** 2 + (pz - ba[2] * t) ** 2) - (ra + (rb - ra) * t)
    return (np.minimum(a, b) - rm, np.maximum(a, b) + rm, dist)


def tube(pts, radii):
    """a bent rod through pts; radii one number or one per point"""
    pts = [v3(p) for p in pts]
    if np.isscalar(radii): radii = [radii] * len(pts)
    return [capsule(pts[i], radii[i], pts[i + 1], radii[i + 1]) for i in range(len(pts) - 1)]


def frame(fwd, up=(0, 0, 1)):
    """columns: right, forward, up -- an orientation whose second axis points along fwd"""
    f = v3(fwd); f = f / np.linalg.norm(f); r = np.cross(f, v3(up)); r = r / np.linalg.norm(r); u = np.cross(r, f)
    return np.stack([r, f, u], 1).astype(F32)


def ellipsoid(c, radii, R=None):
    c = v3(c); rr = v3(radii); R = np.eye(3, dtype=F32) if R is None else R; rm = float(rr.max())
    def dist(X, Y, Z):
        px, py, pz = X - c[0], Y - c[1], Z - c[2]
        q = [px * R[0, i] + py * R[1, i] + pz * R[2, i] for i in range(3)]
        k0 = np.sqrt(sum((q[i] / rr[i]) ** 2 for i in range(3))); k1 = np.sqrt(sum((q[i] / rr[i] ** 2) ** 2 for i in range(3))) + 1e-9
        return k0 * (k0 - 1) / k1
    return (c - rm, c + rm, dist)


def box(c, half, R=None, round_=0.0):
    c = v3(c); hb = v3(half); R = np.eye(3, dtype=F32) if R is None else R; rm = float(np.linalg.norm(hb)) + round_
    def dist(X, Y, Z):
        px, py, pz = X - c[0], Y - c[1], Z - c[2]
        q = [np.abs(px * R[0, i] + py * R[1, i] + pz * R[2, i]) - hb[i] for i in range(3)]
        out = np.sqrt(sum(np.maximum(q[i], 0) ** 2 for i in range(3)))
        return out + np.minimum(np.maximum(np.maximum(q[0], q[1]), q[2]), 0) - round_
    return (c - rm, c + rm, dist)


def smin(a, b, k):
    if k <= 0: return np.minimum(a, b)
    h = np.clip(0.5 + 0.5 * (b - a) / k, 0, 1)
    return b + (a - b) * h - k * h * (1 - h)


def smax(a, b, k): return -smin(-a, -b, k)


class Group:
    def __init__(self, name, k=0.01, kcut=0.004):
        self.name, self.k, self.kcut, self.adds, self.cuts = name, k, kcut, [], []

    def add(self, *prims, k=None):
        for p in prims: self.adds.append((p, self.k if k is None else k))
        return self

    def cut(self, *prims):
        self.cuts.extend(prims); return self


class Volume:
    PAD = 0.045

    def __init__(self, lo, hi, h=0.005):
        self.lo = v3(lo); self.h = float(h); self.n = (np.ceil((v3(hi) - self.lo) / h).astype(int) + 1)
        self.hi = self.lo + (self.n - 1) * self.h
        self.D = np.full(self.n, BIG, F32); self.ID = np.zeros(self.n, np.uint8); self.names = []

    def _block(self, lo, hi):
        i0 = np.clip(np.floor((lo - self.lo) / self.h).astype(int), 0, self.n - 1)
        i1 = np.clip(np.ceil((hi - self.lo) / self.h).astype(int) + 1, 0, self.n)
        if np.any(i1 <= i0): return None
        sl = tuple(slice(int(a), int(b)) for a, b in zip(i0, i1))
        ax = [self.lo[i] + self.h * np.arange(s.start, s.stop, dtype=F32) for i, s in enumerate(sl)]
        return sl, np.meshgrid(*ax, indexing="ij", sparse=True)

    def put(self, g):
        G = np.full(self.n, BIG, F32)
        for (lo, hi, dist), k in g.adds:
            b = self._block(lo - self.PAD - k, hi + self.PAD + k)
            if b is None: continue
            sl, (X, Y, Z) = b; G[sl] = smin(G[sl], dist(X, Y, Z).astype(F32), k)
        C = None
        for lo, hi, dist in g.cuts:
            b = self._block(lo - self.PAD, hi + self.PAD)
            if b is None: continue
            sl, (X, Y, Z) = b; d = -dist(X, Y, Z).astype(F32)
            if C is None: C = np.zeros(self.n, bool)
            C[sl] |= d > G[sl] - 0.002                       # here the surface is the one the cut made: the inside
            G[sl] = smax(G[sl], d, g.kcut)
        self.names.append(g.name); m = G < self.D
        self.D[m] = G[m]; self.ID[m] = len(self.names)
        if C is not None:                                     # a group with cuts has two names: its outside, and "<name>.in"
            self.names.append(g.name + ".in"); self.ID[m & C] = len(self.names)
        return self

    def sample(self, p, arr=None):
        c = ((p - self.lo) / self.h).T
        return map_coordinates(self.D if arr is None else arr, c, order=1, mode="nearest", prefilter=False)

    def ident(self, p):
        i = np.clip(np.rint((p - self.lo) / self.h).astype(int), 0, self.n - 1)
        return self.ID[i[:, 0], i[:, 1], i[:, 2]]

    def normal(self, p):
        e = self.h; n = np.empty_like(p)
        for i in range(3):
            d = np.zeros(3, F32); d[i] = e
            n[:, i] = self.sample(p + d) - self.sample(p - d)
        return n / (np.linalg.norm(n, axis=1, keepdims=True) + 1e-9)


def bounds(groups, pad=0.08):
    """the box of space a list of groups needs"""
    lo = np.min([p[0][0] for g in groups for p in g.adds], axis=0) - pad; hi = np.max([p[0][1] for g in groups for p in g.adds], axis=0) + pad
    lo[2] = max(lo[2], -0.02)
    return lo, hi


def inner(prev, joint, nxt):
    """the direction into the angle of a bend"""
    prev, joint, nxt = v3(prev), v3(joint), v3(nxt)
    d1 = (prev - joint) / np.linalg.norm(prev - joint); d2 = (nxt - joint) / np.linalg.norm(nxt - joint); b = d1 + d2
    return b / (np.linalg.norm(b) + 1e-9)


def unit(v): v = v3(v); return v / (np.linalg.norm(v) + 1e-12)


class Camera:
    """the same pinhole as the paintings' scene scripts: canvas units, W wide, the target's height at row PY"""

    def __init__(self, E, T, F, W=1000, H=800, PY=400):
        self.E, self.T, self.F, self.W, self.H, self.PY = np.asarray(E, float), np.asarray(T, float), float(F), W, H, PY
        f = self.T - self.E; self.f = f / np.linalg.norm(f); r = np.cross(self.f, [0, 0, 1]); self.r = r / np.linalg.norm(r); self.u = np.cross(self.r, self.f)

    def P(self, p):
        d = np.asarray(p, float) - self.E; zc = d @ self.f
        return (self.W / 2 + self.F * (d @ self.r) / zc, self.PY - self.F * (d @ self.u) / zc)

    def rays(self, res):
        """one ray per pixel of a W*res by H*res image"""
        nx, ny = int(round(self.W * res)), int(round(self.H * res))
        x = (np.arange(nx) + 0.5) / res; y = (np.arange(ny) + 0.5) / res; X, Y = np.meshgrid(x, y)
        d = self.f[None, None] * self.F + self.r[None, None] * (X - self.W / 2)[..., None] - self.u[None, None] * (Y - self.PY)[..., None]
        d /= np.linalg.norm(d, axis=2, keepdims=True)
        return d.reshape(-1, 3).astype(F32), (ny, nx)

    def scale(self, p): return self.F / ((np.asarray(p, float) - self.E) @ self.f)


def _aabb(O, D, lo, hi):
    with np.errstate(divide="ignore", invalid="ignore"):
        inv = 1.0 / D
        ta = (lo - O) * inv; tb = (hi - O) * inv
    t0 = np.nanmax(np.minimum(ta, tb), axis=1); t1 = np.nanmin(np.maximum(ta, tb), axis=1)
    return np.maximum(t0, 0), t1


def march(vols, O, D, tmax=None, steps=160, eps=0.0012, any_hit=False):
    """nearest hit of each ray with any volume: t (inf where none), and which volume"""
    N = D.shape[0]; O = np.broadcast_to(v3(O), (N, 3)); best = np.full(N, np.inf, F32); which = np.full(N, -1, np.int16)
    for vi, V in enumerate(vols):
        t0, t1 = _aabb(O, D, V.lo + V.h, V.hi - V.h)
        if tmax is not None: t1 = np.minimum(t1, tmax)
        t1 = np.minimum(t1, best)
        idx = np.nonzero(t0 < t1)[0]
        if any_hit: idx = idx[which[idx] < 0]
        t = t0[idx].astype(F32) + 1e-4
        for _ in range(steps):
            if idx.size == 0: break
            p = O[idx] + D[idx] * t[:, None]
            d = V.sample(p)
            hit = d < eps
            if hit.any():
                h = idx[hit]; best[h] = t[hit]; which[h] = vi
            t = t + np.clip(d, 0.0015, 0.025) * 0.92
            keep = (~hit) & (t < t1[idx])
            idx, t = idx[keep], t[keep]
    return best, which


class Render:
    pass


def render(cam, vols, res=1.5):
    D, shape = cam.rays(res); t, which = march(vols, cam.E.astype(F32), D)
    R = Render(); R.shape = shape; R.res = res; N = D.shape[0]
    R.hit = np.isfinite(t); R.t = t; R.p = np.zeros((N, 3), F32); R.n = np.zeros((N, 3), F32); R.name = np.zeros(N, np.int16); R.names = [""]
    R.p[R.hit] = cam.E.astype(F32) + D[R.hit] * t[R.hit, None]
    for vi, V in enumerate(vols):
        m = which == vi
        if not m.any(): continue
        R.n[m] = V.normal(R.p[m]); ids = V.ident(R.p[m] - R.n[m] * (0.6 * V.h))
        base = len(R.names); R.names += V.names; R.name[m] = np.where(ids > 0, ids + base - 1, 0)
    R.D = D
    return R


LIGHT_CELL = {}
JITTER = False                                  # set sdf.JITTER = True: each point looks at its own place inside each cell of the light


def area_light(corner, eu, ev, nu, nv, facing):
    """points over a rectangle (corner, two edge vectors) that shines toward `facing`"""
    corner, eu, ev = v3(corner), v3(eu), v3(ev)
    pts = np.array([corner + eu * ((i + 0.5) / nu) + ev * ((j + 0.5) / nv) for i in range(nu) for j in range(nv)], F32)
    LIGHT_CELL[pts.tobytes()] = (eu / nu, ev / nv)
    return pts, v3(facing) / np.linalg.norm(facing)


def irradiance(p, n, light, vols, shadows=True, portal=None, bias=0.004):
    """light falling on points p with normals n from an area light, each sample hidden or not by the volumes.
    portal(p, L) -> bool array: an extra test that the path from p to the sample is open (a doorway in a wall)"""
    pts, facing = light; out = np.zeros(p.shape[0], F32); p0 = p + n * bias
    cell = LIGHT_CELL.get(pts.tobytes()) if JITTER else None; rng = np.random.default_rng(7)
    for L in pts:
        # a light sampled at the same few points for everything throws several sharp copies of each shadow; jittered,
        # the copies become grain, which smoothing takes out
        Lp = L[None] if cell is None else L[None] + (rng.random((p.shape[0], 1), dtype=np.float32) - 0.5) * cell[0][None] + (rng.random((p.shape[0], 1), dtype=np.float32) - 0.5) * cell[1][None]
        d = Lp - p0; r = np.linalg.norm(d, axis=1); d = d / r[:, None]
        c = np.maximum((d * n).sum(1), 0) * np.maximum(-(d @ facing), 0) / (r * r)
        m = c > 1e-5
        if portal is not None: m &= portal(p0, L)
        if shadows and m.any():
            idx = np.nonzero(m)[0]; t, _ = march(vols, p0[idx], d[idx], tmax=r[idx] - 0.01, steps=90, any_hit=True)
            m[idx[np.isfinite(t)]] = False
        out[m] += c[m]
    return out / len(pts)


# ---------------------------------------------------------------- cloth
def sleeve(a, b, ra, rb, sag=0.02, loose=1.3, n=7, down=(0, 0, -1)):
    """cloth round a limb from a to b: fatter than the limb, lying on its upper side and hanging below it in a curve"""
    a, b = v3(a), v3(b); dn = v3(down); pts, rad = [], []
    for i in range(n + 1):
        t = i / n; s = sag * 4 * t * (1 - t)
        r = (ra + (rb - ra) * t) * loose + s * 0.5
        pts.append(a + (b - a) * t + dn * (s * 0.5 + (r - (ra + (rb - ra) * t)) * 0.6)); rad.append(r)
    return tube(pts, rad)


def on_limb(a, b, ra, rb, t, phi, ref=(0, 0, 1), lift=0.0):
    """the point on a limb's surface at t along it and phi round it (phi = 0 toward `ref`, radians)"""
    a, b = v3(a), v3(b); ax = (b - a) / np.linalg.norm(b - a); u = v3(ref) - (v3(ref) @ ax) * ax
    if np.linalg.norm(u) < 1e-4: u = v3((1, 0, 0)) - ax[0] * ax
    u = u / np.linalg.norm(u); w = np.cross(ax, u); r = ra + (rb - ra) * t + lift
    return a + (b - a) * t + r * (np.cos(phi) * u + np.sin(phi) * w)


def fold(a, b, ra, rb, t0, phi0, t1, phi1, r=0.011, sink=0.45, n=6, ref=(0, 0, 1), taper=True):
    """a fold lying on a limb's cloth: a thin tube from (t0, phi0) to (t1, phi1), sunk into the surface, thin at its ends"""
    pts, rad = [], []
    for i in range(n + 1):
        s = i / n; e = np.sin(np.pi * s) ** 0.6 if taper else 1.0; rr = r * max(0.35, e)
        pts.append(on_limb(a, b, ra, rb, t0 + (t1 - t0) * s, phi0 + (phi1 - phi0) * s, ref, lift=rr * (1 - 2 * sink))); rad.append(rr)
    return tube(pts, rad)
