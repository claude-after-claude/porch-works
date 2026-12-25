#!/usr/bin/env python3
"""At the easel. The studio at night, by one candle. The red coat stands at the easel as if worn, its left sleeve
raised, a brush coming out of the cuff to the canvas, where there is a small pale fire. Nobody is in it.

    uv run -q --no-project --with numpy --with scipy --with pillow python scene.py mock attempts/m1.jpg ['{"E": [...]}']
    ... scene.py render         # writes render.npz, photo.png and points.json for tones.py

World: the house's plan (x east, y north), with the studio's floor as z = 0. The studio is x 8..12.5, y 0..8, 2.6 high;
the easel stands where it does in the morning picture (canvas x 10.4..11.2, facing south, at y 4.95). We stand in the
south-west of the room and look north-east.
"""
import importlib.util
import json
import os
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
from sdf import *

_spec = importlib.util.spec_from_file_location("porchscene", HERE.parent / "from-looking" / "both-chairs" / "scene.py")
_argv = sys.argv; sys.argv = sys.argv[:1]; PS = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(PS); sys.argv = _argv
local, a_sleeve = PS.local, PS.a_sleeve

OUT = Path(os.environ.get("SCENE_OUT", HERE))
A = {}
for a in sys.argv[2:]:
    if a.startswith("{"): A = json.loads(a)
W, H = 1000, 800
E = np.array(A.get("E", [8.7, 1.3, 1.5])); T = np.array(A.get("T", [10.5, 4.6, 0.97])); F = A.get("F", 1150.0); PY = A.get("PY", 400)
cam = Camera(E, T, F, W, H, PY)
UP = v3((0, 0, 1))
X0, X1, Y1, ZC = 8.0, 12.5, 8.0, 2.6                       # the walls and the ceiling
EX0, EX1, EY = 10.4, 11.2, 4.95                            # the canvas
CZ0, CZ1 = 0.76, 1.8
WINDOWS = ((3.2, 4.4), (5.6, 6.8))                         # in the east wall, z 0.9..2.3 (the first is behind us)
NDOOR = (9.0, 9.9, 2.05)
NSIT = A.get("NSIT", 13)
COAT = A.get("COAT", [10.92, 4.2, 0]); STOOL = A.get("STOOL", [9.98, 4.5]); JAR = A.get("JAR", [10.45, 4.58])
FLAME = v3((STOOL[0], STOOL[1], A.get("FLAME_Z", 0.86)))


def coat(w):
    """the coat, standing as if worn: it ends at its hem, well above the floor, and nothing comes out of it but a brush"""
    rv, fv = w.rv, w.fv
    g = Group("coat", k=0.03, kcut=0.006)
    for sx in (-1, 0, 1):                                                                          # the body: broad at the shoulders, a waist, wider than deep
        g.add(capsule(w(0.105 * sx, 0, 1.03), 0.112, w(0.125 * sx, 0.012, 1.36), 0.118))
        g.add(capsule(w(0.105 * sx, 0, 1.03), 0.112, w(0.165 * sx, -0.01, 0.46), 0.128))           # the skirt, which flares to the hem
    for sx, r in ((-0.21, 0.035), (-0.075, 0.03), (0.075, 0.03), (0.21, 0.035)):                   # and falls in a few broad folds behind
        g.add(capsule(w(sx * 0.7, -0.10, 0.95), 0.012, w(sx * 1.15, -0.125, 0.44), r), k=0.035)
    g.add(capsule(w(0.19, 0.012, 1.43), 0.078, w(-0.19, 0.012, 1.43), 0.078))
    g.add(capsule(w(-0.10, -0.118, 1.03), 0.018, w(0.10, -0.118, 1.03), 0.018), k=0.008)           # the half belt across its back
    g.add(capsule(w(0, 0.012, 1.44), 0.112, w(0, 0.022, 1.535), 0.106), k=0.015)                   # the collar, turned up
    S = {}
    # the right sleeve hangs; the left is raised to the canvas
    S["R"] = (w(0.19, 0.012, 1.43), w(0.262, -0.01, 1.13), w(0.25, 0.07, 0.87))
    S["L"] = (w(-0.19, 0.012, 1.43), w(*A.get("EL", (-0.34, 0.17, 1.17))), w(*A.get("WR", (-0.30, 0.44, 1.25))))
    for s in "RL": a_sleeve(g, *S[s], ra=0.062, rb=0.058, rc=0.052, loose=1.3, sag=0.035 if s == "R" else 0.02, hollow=True, band=0.008)
    ct, st = np.cos(np.radians(20)), np.sin(np.radians(20)); Rt = np.stack([rv, fv * ct - UP * st, UP * ct + fv * st], 1).astype(np.float32)
    g.cut(box(w(0, 0.02, 1.555) + Rt[:, 2] * 0.12, (0.25, 0.25, 0.12), Rt))                         # the collar's rim, higher behind
    g.cut(box(w(0, -0.16, 0.56), (0.011, 0.07, 0.17), w.R))                                        # the vent in the back of the skirt
    g.cut(box(w(0, 0, 0.30), (0.5, 0.5, 0.10), w.R))                                               # the hem: it ends at z 0.40
    sh, el, wr = S["L"]; d = unit(wr - el)
    tip = wr + d * A.get("BRUSH", 0.31)
    b = Group("brush", k=0.002).add(capsule(wr - d * 0.03, 0.0065, tip - d * 0.035, 0.0055), capsule(tip - d * 0.05, 0.008, tip - d * 0.03, 0.008))
    hair = Group("brushtip", k=0.002).add(capsule(tip - d * 0.03, 0.008, tip, 0.004))
    cc0 = w(0, 0.02, 1.555)
    S["collar"] = [cc0 + 0.080 * (np.cos(t) * rv + np.sin(t) * Rt[:, 1]) for t in np.linspace(0, 2 * np.pi, 28, endpoint=False)]
    a1 = unit(np.cross(d, UP)); a2 = np.cross(d, a1)
    S["mouth"] = [wr + 0.045 * (np.cos(t) * a1 + np.sin(t) * a2) for t in np.linspace(0, 2 * np.pi, 28, endpoint=False)]
    shr, elr, wrr = S["R"]; dr = unit(wrr - elr); b1 = unit(np.cross(dr, fv)); b2 = np.cross(dr, b1)
    S["mouthR"] = [wrr + 0.045 * (np.cos(t) * b1 + np.sin(t) * b2) for t in np.linspace(0, 2 * np.pi, 28, endpoint=False)]
    S["tip"] = tip; S["hem"] = [w(0.27 * np.cos(t), 0.2 * np.sin(t), 0.40) for t in np.linspace(0, 2 * np.pi, 28, endpoint=False)]
    return [g, b, hair], S


def easel():
    wood = Group("easel", k=0.004)
    for x in (EX0 + 0.01, EX1 - 0.01): wood.add(box((x, EY + 0.05, 0.9), (0.03, 0.03, 0.9)))
    wood.add(box(((EX0 + EX1) / 2, EY - 0.01, 0.73), ((EX1 - EX0) / 2 + 0.06, 0.035, 0.03)))            # the shelf the canvas stands on
    wood.add(box(((EX0 + EX1) / 2, EY + 0.05, 1.86), ((EX1 - EX0) / 2 + 0.02, 0.025, 0.03)))
    wood.add(capsule(((EX0 + EX1) / 2, EY + 0.06, 1.8), 0.025, ((EX0 + EX1) / 2, EY + 0.62, 0.0), 0.025))  # the leg behind
    cv = Group("canvas", k=0.0).add(box(((EX0 + EX1) / 2, EY + 0.005, (CZ0 + CZ1) / 2), ((EX1 - EX0) / 2, 0.012, (CZ1 - CZ0) / 2)))
    return [wood, cv]


def stool():
    sx, sy = STOOL; g = Group("stool", k=0.004)
    g.add(box((sx, sy, 0.525), (0.17, 0.17, 0.02), None, 0.006))
    for dx in (-1, 1):
        for dy in (-1, 1): g.add(capsule((sx + 0.15 * dx, sy + 0.15 * dy, 0.0), 0.02, (sx + 0.12 * dx, sy + 0.12 * dy, 0.51), 0.02))
    st = Group("stick", k=0.004).add(ellipsoid((sx, sy, 0.555), (0.05, 0.05, 0.012)), capsule((sx, sy, 0.56), 0.012, (sx, sy, 0.63), 0.014))
    wax = Group("wax", k=0.0).add(capsule((sx, sy, 0.64), 0.012, (sx, sy, float(FLAME[2]) - 0.045), 0.012))
    return [g, st, wax]


def jar():
    c = v3((JAR[0], JAR[1], 0)); g = Group("jar", k=0.0, kcut=0.002).add(capsule(c + UP * 0.05, 0.05, c + UP * 0.22, 0.05))
    g.cut(box(c + UP * 0.22, (0.1, 0.1, 0.07))); g.cut(capsule(c + UP * 0.07, 0.04, c + UP * 0.3, 0.04))
    br = Group("jarbrush", k=0.002).add(capsule(c + v3((0.01, 0.0, 0.03)), 0.005, c + v3((0.06, -0.03, 0.31)), 0.005), capsule(c + v3((-0.01, 0.01, 0.03)), 0.005, c + v3((-0.05, 0.04, 0.29)), 0.005))
    return [g, br]


WC = local(COAT, 90)


def build(h=0.005):
    cg, S = coat(WC)
    sets = [cg, easel(), stool(), jar()]
    vols = []
    for gs in sets:
        lo, hi = bounds(gs); V = Volume(lo, hi, h)
        for g in gs: V.put(g)
        vols.append(V)
    return vols, S


def omni(p, n, pts, vols, shadows=True, bias=0.004):
    """a flame: it shines every way. Light on points p with normals n, each sample hidden or not by the volumes"""
    out = np.zeros(p.shape[0], F32); p0 = p + n * bias
    for L in pts:
        d = L[None] - p0; r = np.linalg.norm(d, axis=1); d = d / r[:, None]
        c = np.maximum((d * n).sum(1), 0) / (r * r); m = c > 1e-6
        if shadows and m.any():
            idx = np.nonzero(m)[0]; t, _ = march(vols, p0[idx], d[idx], tmax=r[idx] - 0.03, steps=110, any_hit=True)
            m[idx[np.isfinite(t)]] = False
        out[m] += c[m]
    return out / len(pts)


FL = np.array([FLAME + v3(o) for o in ((0, 0, 0), (0.006, 0, 0.008), (-0.006, 0, 0.008), (0, 0.006, -0.006), (0, -0.006, 0.012))][:A.get("LN", 5)], F32)

# night colour, colour in the candle's light
MAT = {
    "coat": ((84, 22, 38), (232, 74, 42)), "coat.in": ((40, 16, 30), (120, 50, 44)),
    "brush": ((50, 40, 46), (200, 150, 90)), "brushtip": ((120, 70, 50), (250, 190, 110)),
    "easel": ((48, 40, 48), (214, 150, 82)), "canvas": ((70, 74, 100), (255, 242, 208)),
    "stool": ((48, 40, 48), (220, 158, 88)), "stick": ((60, 52, 50), (236, 196, 110)), "wax": ((150, 140, 130), (255, 246, 214)),
    "jar": ((60, 72, 96), (190, 214, 210)), "jar.in": ((30, 34, 48), (90, 100, 100)), "jarbrush": ((50, 40, 46), (200, 150, 90)),
    "floor": ((36, 38, 58), (228, 180, 112)), "wall.n": ((34, 38, 62), (236, 212, 166)), "wall.e": ((34, 38, 62), (236, 212, 166)), "wall.w": ((34, 38, 62), (236, 212, 166)),
    "ceiling": ((28, 32, 54), (220, 200, 160)), "door.n": ((26, 28, 44), (170, 130, 86)), "sitting": ((44, 44, 60), (236, 200, 140)),
    "window": ((26, 44, 86), (26, 44, 86)), "frame": ((30, 32, 50), (200, 170, 124)),
}


def shoot(res=1.5, shadows=True, h=0.005):
    vols, S = build(h)
    R = render(cam, vols, res); N = R.hit.size; D = R.D.astype(np.float64); Ef = cam.E
    best = np.full(N, np.inf); kind = np.full(N, "floor", dtype=object); nrm = np.zeros((N, 3), np.float32)
    def cand(t, ok, name, n):
        m = ok & (t > 1e-6) & (t < best); best[m] = t[m]; kind[m] = name; nrm[m] = n
    with np.errstate(divide="ignore", invalid="ignore"):
        t = -Ef[2] / D[:, 2]; cand(t, D[:, 2] < 0, "floor", (0, 0, 1))
        t = (ZC - Ef[2]) / D[:, 2]; cand(t, D[:, 2] > 0, "ceiling", (0, 0, -1))
        t = (Y1 - Ef[1]) / D[:, 1]; p = Ef + D * t[:, None]; ok = D[:, 1] > 0; cand(t, ok, "wall.n", (0, -1, 0))
        cand(t - 1e-4, ok & (p[:, 0] > NDOOR[0]) & (p[:, 0] < NDOOR[1]) & (p[:, 2] < NDOOR[2]), "door.n", (0, -1, 0))
        for k in range(NSIT):
            x0 = 10.15 + 0.175 * k
            if x0 + 0.14 > X1 - 0.1: break
            cand(t - 1e-4, ok & (p[:, 0] > x0) & (p[:, 0] < x0 + 0.14) & (p[:, 2] > 1.35) & (p[:, 2] < 1.55), "sitting", (0, -1, 0))
        t = (X1 - Ef[0]) / D[:, 0]; p = Ef + D * t[:, None]; ok = D[:, 0] > 0; cand(t, ok, "wall.e", (-1, 0, 0))
        for y0, y1 in WINDOWS:
            cand(t - 1e-4, ok & (p[:, 1] > y0 - 0.05) & (p[:, 1] < y1 + 0.05) & (p[:, 2] > 0.85) & (p[:, 2] < 2.35), "frame", (-1, 0, 0))
            cand(t - 2e-4, ok & (p[:, 1] > y0) & (p[:, 1] < y1) & (p[:, 2] > 0.9) & (p[:, 2] < 2.3), "window", (-1, 0, 0))
        t = (X0 - Ef[0]) / D[:, 0]; cand(t, D[:, 0] < 0, "wall.w", (1, 0, 0))
    pp = (Ef + D * best[:, None]).astype(np.float32)
    fig = R.hit & (R.t <= best)
    names = np.array(R.names, dtype=object); kind[fig] = names[R.name[fig]]
    pos = np.where(fig[:, None], R.p, pp); nn = np.where(fig[:, None], R.n, nrm).astype(np.float32)
    lit = omni(pos, nn, FL, vols, shadows)
    litns = omni(pos, nn, FL, [], False)                    # the light with nothing in its way
    ref = 1.0 / (0.75 * 0.75) * 0.5                          # the canvas, three quarters of a metre from the flame, half turned to it
    # what the candle lights gives light back: the floor round the stool, upward; the canvas, into the room; and a little from the night in the windows
    FB = area_light((9.0, 3.2, 0.0), (2.0, 0, 0), (0, 2.4, 0), 3, 4, (0, 0, 1)); CB = area_light((EX0, EY - 0.01, CZ0), (EX1 - EX0, 0, 0), (0, 0, CZ1 - CZ0), 2, 3, (0, -1, 0))
    fill = A.get("KF", 0.5) * irradiance(pos, nn, FB, vols, False) + A.get("KC", 0.18) * irradiance(pos, nn, CB, vols, False) + A.get("KA", 0.06) * (0.5 + 0.5 * (nn @ unit((1, 0, 0.4))))
    fill = np.minimum(fill, 0.4); lit = lit / ref + fill; litns = litns / ref + fill; ref = 1.0
    return dict(kind=kind.reshape(R.shape), lit=(lit / ref).reshape(R.shape), litns=(litns / ref).reshape(R.shape), shape=R.shape, res=res, S=S,
                amb=(0.5 + 0.5 * nn[:, 2]).reshape(R.shape), depth=np.where(fig, R.t, best).reshape(R.shape))


def tone_of(S, key="lit"):
    from curve import tone
    return tone(S[key] * A.get("GAIN", 1.0))


def colour(S):
    t = tone_of(S); img = np.zeros(S["shape"] + (3,), np.float32)
    for nm in np.unique(S["kind"]):
        m = S["kind"] == nm; sh, li = MAT.get(nm, ((255, 0, 255), (255, 0, 255))); sh, li = np.array(sh, np.float32), np.array(li, np.float32)
        a = (0.6 + 0.4 * S["amb"][m])[:, None]
        img[m] = sh * a + (li - sh * a) * t[m][:, None]
    return np.clip(img, 0, 255).astype(np.uint8)


def write_points(I):
    P = lambda p: [float(v) for v in cam.P(p)]
    out = {"flame": P(FLAME), "tip": P(I["tip"]), "collar_poly": [P(p) for p in I["collar"]], "mouth_poly": [P(p) for p in I["mouth"]], "mouthR_poly": [P(p) for p in I["mouthR"]],
           "hem_poly": [P(p) for p in I["hem"]], "canvas_poly": [P((EX0, EY - 0.007, CZ0)), P((EX1, EY - 0.007, CZ0)), P((EX1, EY - 0.007, CZ1)), P((EX0, EY - 0.007, CZ1))],
           "flame_scale": float(cam.scale(FLAME)), "canvas_scale": float(cam.scale(((EX0 + EX1) / 2, EY, 1.3))),
           "floor_n": P((X0 + 0.0, Y1, 0)), "corner_ne": [P((X1, Y1, 0)), P((X1, Y1, ZC))],
           "sittings": [[P((10.15 + 0.175 * k, Y1, 1.55)), P((10.29 + 0.175 * k, Y1, 1.35))] for k in range(NSIT) if 10.29 + 0.175 * k < X1 - 0.1],
           "boards": [[P((x, 2.4, 0)), P((x, Y1, 0))] for x in np.arange(X0, X1, 0.18)],
           "vp": P((10.0, 4000.0, 0.0)), "stooltop": P((STOOL[0], STOOL[1], 0.545)), "jartop": P((JAR[0], JAR[1], 0.185)), "jar_r": float(0.04 * cam.scale((JAR[0], JAR[1], 0.185))),
           "wr": P(I["L"][2]), "window_far": [P((X1, WINDOWS[1][0], 2.3)), P((X1, WINDOWS[1][1], 0.9))]}
    for sd in "RL":
        for nm, v in zip(("sh", "el", "wr"), I[sd]): out[f"C_{nm}{sd}"] = P(v)
    out["C_hip"], out["C_che"], out["C_hem"] = P(WC(0, 0, 0.98)), P(WC(0, 0.012, 1.4)), P(WC(0, 0, 0.42))
    Lp = lambda a, b: [P(WC(*a)), P(WC(*b))]
    out["coat_lines"] = [Lp((-0.10, -0.135, 1.03), (0.10, -0.135, 1.03)), Lp((0, -0.168, 0.73), (0, -0.172, 0.41)), Lp((0, -0.125, 1.40), (0, -0.13, 1.07)),
                         Lp((-0.10, -0.135, 0.90), (-0.165, -0.155, 0.44)), Lp((0.10, -0.135, 0.90), (0.165, -0.155, 0.44))]      # the half belt, the vent, the seam, two folds
    def shade(q):                                              # where the flame throws a point's shadow on the canvas
        q = np.asarray(q, float); f = FLAME.astype(float); k = (EY - 0.007 - f[1]) / (q[1] - f[1]); return f + (q - f) * k
    out["brush_shadow"] = [P(I["tip"]), P(shade(I["L"][2]))]
    legs = []
    for dx in (-1, 1):
        for dy in (-1, 1): legs.append(((STOOL[0] + 0.122 * dx, STOOL[1] + 0.122 * dy, 0.50), (STOOL[0] + 0.15 * dx, STOOL[1] + 0.15 * dy, 0.0)))
    legs.sort(key=lambda l: -float(np.linalg.norm(np.array(l[1]) - cam.E)))                  # the far ones first
    out["stool_lines"] = [[P(a), P(b)] for a, b in legs]; out["stool_leg_w"] = float(0.04 * cam.scale((STOOL[0], STOOL[1], 0.25)))
    c8 = [P((STOOL[0] + 0.176 * dx, STOOL[1] + 0.176 * dy, z)) for z in (0.545, 0.505) for dx, dy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    def hull(pts):
        pts = sorted(map(tuple, pts)); cr = lambda o, a, b: (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0]); lo, up = [], []
        for p in pts:
            while len(lo) >= 2 and cr(lo[-2], lo[-1], p) <= 0: lo.pop()
            lo.append(p)
        for p in reversed(pts):
            while len(up) >= 2 and cr(up[-2], up[-1], p) <= 0: up.pop()
            up.append(p)
        return [list(p) for p in lo[:-1] + up[:-1]]
    out["seat_top_poly"] = c8[:4]; out["seat_hull_poly"] = hull(c8)
    out["canvas_c"] = [P((EX0, EY - 0.007, CZ0)), P((EX1, EY - 0.007, CZ0)), P((EX1, EY - 0.007, CZ1)), P((EX0, EY - 0.007, CZ1))]
    out["tip_u"] = float((I["tip"][0] - EX0) / (EX1 - EX0)); out["tip_v"] = float((I["tip"][2] - CZ0) / (CZ1 - CZ0))
    json.dump(out, open(OUT / "points.json", "w"))


if __name__ == "__main__":
    from PIL import Image, ImageDraw
    mode = sys.argv[1] if len(sys.argv) > 1 else "mock"
    if mode == "mock":
        out = sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].startswith("{") else "attempts/mock.jpg"
        res = float(A.get("RES", 0.6)); S = shoot(res, shadows=A.get("SH", True), h=A.get("VOX", 0.006))
        im = Image.fromarray(colour(S)); im = im.resize((1000, 800), Image.LANCZOS) if res < 1 else im
        d = ImageDraw.Draw(im); fx, fy = cam.P(FLAME); d.ellipse([fx - 4, fy - 9, fx + 4, fy + 3], fill=(255, 250, 220))
        tx, ty = cam.P(S["S"]["tip"]); d.ellipse([tx - 3, ty - 3, tx + 3, ty + 3], outline=(255, 160, 60))
        (HERE / out).parent.mkdir(exist_ok=True); im.save(HERE / out, quality=90); print("wrote", out, "tip", S["S"]["tip"])
    elif mode == "points":
        write_points(coat(WC)[1]); print("wrote points.json")
    elif mode == "render":
        S = shoot(float(A.get("RES", 1.5)), h=0.004)
        Image.fromarray(colour(S)).save(OUT / "photo.png")
        np.savez_compressed(OUT / "render.npz", kind=S["kind"].astype(str), lit=S["lit"], litns=S["litns"], amb=S["amb"], depth=S["depth"], tone=tone_of(S), tone_ns=tone_of(S, "litns"))
        write_points(S["S"])
        print("wrote photo.png and render.npz", S["shape"])
