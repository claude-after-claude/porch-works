#!/usr/bin/env python3
"""At the easel: the scene (scene.py render) measured as tone masses, like a photograph, and each tone given its mix.

    ../mm tones.py

Planes (floor, walls, ceiling, the canvas on the easel): the candle's light on each, with nothing in its way, is a
field with no edge, written as a grid (FIELD[plane]) and painted as one passage. What stands in the light's way takes
a share of it, and those shares are the shadows' tones (parts "sh_<plane>"). Things (the coat, the easel, the stool,
the candle, the jar) are tone masses. Writes tonephoto.png, masses.json, mock-masses.jpg, chunks/00m-masses.lua and
chunks/00q-tones.lua.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).parent; (HERE / "chunks").mkdir(exist_ok=True)
sys.path.insert(0, str(HERE.parent))
import cv2
import numpy as np
from masses import Photo, lua_lines, measure

LADJ = HERE / "ladders.json"
from curve import tone as curve
ren = np.load(HERE / "render.npz"); kind = ren["kind"]; tone = curve(ren["lit"]); tns = curve(ren["litns"])
ratio = np.clip(ren["lit"] / np.maximum(ren["litns"], 1e-5), 0, 1)
P = json.loads((HERE / "points.json").read_text())


def k(*names): return np.isin(kind, names)


PLANES = {"floor": k("floor"), "walln": k("wall.n", "door.n", "sitting"), "walle": k("wall.e", "frame", "window"), "wallw": k("wall.w"), "ceiling": k("ceiling"), "canvas": k("canvas")}
PLANES = {n: m for n, m in PLANES.items() if m.sum() > 400}
anyplane = np.zeros(kind.shape, bool)
for m in PLANES.values(): anyplane |= m
R_LO, R_HI = 0.1, 0.9
u = np.where(anyplane, R_LO + (R_HI - R_LO) * ratio, tone)             # on a plane the photograph shows the share of light kept; on a thing, its tone
cv2.imwrite(str(HERE / "tonephoto.png"), cv2.cvtColor((np.clip(u, 0, 1) * 255).astype(np.uint8), cv2.COLOR_GRAY2BGR))
ph = Photo(HERE / "tonephoto.png"); K = ph.K

SIL = {}
for n, m in PLANES.items():
    sh = m & (ratio < 0.86) & (tns - tone > 0.05)                      # a shadow that can be seen
    sh = ph.clean(sh, 10.0 if n == "canvas" else 1.2, 2)                # on the canvas the brush's thin shadow is drawn by hand (measured, it came out a grey stick)
    if sh.sum() > 150: SIL["sh_" + n] = sh
THINGS = {"easel": k("easel"), "stool": k("stool"), "stick": k("stick"), "wax": k("wax"), "jar": k("jar", "jar.in"), "jarbrush": k("jarbrush"), "coat": k("coat", "coat.in")}
for n, m in THINGS.items():
    if m.sum() > 30: SIL[n] = ph.clean(m, 0, 0)
LADDER = dict(easel="wood", stool="wood", stick="brass", wax="canvas3", jar="cup", jarbrush="wood", coat="coat3", floor="floor3", walln="wall", walle="wall", wallw="wall", ceiling="wall", canvas="canvas3")
TH = int(255 * (R_LO + (R_HI - R_LO) * 0.45))
PARTS = {
    "easel": dict(s=1.0, q=[0.35, 0.65, 0.88], eps=0.6, a=14, oeps=0.5), "stool": dict(s=1.4, q=[0.45, 0.72], eps=0.7, a=30),
    "stick": dict(s=0.6, q=[0.5], eps=0.4, a=3), "wax": dict(s=0.6, q=[0.5], eps=0.4, a=3), "jar": dict(s=0.7, q=[0.4, 0.75], eps=0.5, a=4), "jarbrush": dict(s=0.6, q=[], eps=0.4, a=3),
    "coat": dict(s=2.0, t=[36, 60, 100, 150, 195, 228], eps=1.0, a=24, oeps=0.8),      # tones at fixed lightnesses: most of the coat is its dark side, and quantiles gave that side three tones a hair apart
}
for n in list(SIL):
    if n.startswith("sh_"): PARTS[n] = dict(s=1.6, t=[TH], eps=1.0, a=40, oeps=0.9)
for n, m in SIL.items():
    if "t" in PARTS[n]: continue
    w = ph.blur(m.astype(np.float32), PARTS[n]["s"]); Ls = ph.blur(ph.LUM * m, PARTS[n]["s"]) / np.maximum(w, 1e-3)
    ts = sorted({int(round(float(v))) for v in np.quantile(Ls[m], PARTS[n]["q"])}) if PARTS[n]["q"] else []
    PARTS[n]["t"] = [t for i, t in enumerate(ts) if i == 0 or t - ts[i - 1] >= 3]
ORDER = list(SIL)
flat = {n: (m, (120, 120, 120)) for n, m in PLANES.items()}
flat.update({"window": (k("window"), (26, 44, 86)), "frame": (k("frame"), (40, 44, 60)), "door": (k("door.n"), (40, 36, 44)), "brush": (k("brush", "brushtip"), (120, 90, 60)),
             "things": (k("easel", "canvas", "stool", "stick", "wax", "jar", "jar.in", "jarbrush", "coat", "coat.in", "brush", "brushtip"), (200, 60, 40))})
M = measure(ph, SIL, PARTS, ORDER, HERE, flat=flat)
sharp = {n for n in SIL if n in ("easel",)}
lines = lua_lines(M, sharp=sharp)
for n in list(PLANES) + ["window", "frame", "door"]:                    # these have corners
    ps = [q for q in M[n]["outline"] if q["depth"] == 0]; hs = [q for q in M[n]["outline"] if q["depth"] == 1]
    f = lambda qs: " + ".join("poly({" + ", ".join("{%g, %g}" % p for p in q["pts"]) + "})" for q in qs)
    if ps: lines.append(f'MSO["{n}"] = ' + (f"({f(ps)}) - ({f(hs)})" if hs else f(ps)))
(HERE / "chunks" / "00m-masses.lua").write_text("\n".join(lines) + "\n")

LAD = json.loads(LADJ.read_text())
def lum(c): return 0.3 * c[0] + 0.59 * c[1] + 0.11 * c[2]
def on_ladder(name):
    lad = LAD[name]; ts = [s[0] for s in lad["steps"]]; L = np.maximum.accumulate([lum(s[1:]) for s in lad["steps"]]); L01 = (L - L[0]) / max(1e-6, L[-1] - L[0])
    return lambda v: np.interp(v, L01, ts)

out = ["-- written by tones.py; do not edit. TT[part]: where on its ladder each tone is (0 night, 1 in the candle's light). AT[part]: points inside it.", "TT = {}; AT = {}; LADDER_OF = {}; FIELD = {}; FRANGE = {}; SHR = {}; SHT = {}"]
def inside_pts(m, n=3):
    d = cv2.distanceTransform(m.astype(np.uint8), cv2.DIST_L2, 5); pts = []
    for _ in range(n):
        y, x = np.unravel_index(np.argmax(d), d.shape)
        if d[y, x] < 2: break
        pts.append((x / K, y / K)); cv2.circle(d, (int(x), int(y)), int(max(20, d[y, x] * 3)), 0, -1)
    return pts
for n in ORDER:
    pts = inside_pts(SIL[n])
    at = ", ".join("{%.1f, %.1f}" % p for p in pts)
    if n.startswith("sh_"):
        rs = [(b["rgb"][0] / 255 - R_LO) / (R_HI - R_LO) for b in M[n]["bands"]]
        # a shadow's own tone: what light is left in it (given back by the floor and the canvas, and the night), which is
        # much the same all over the room. (Painted as a share of the plane's own light, the shadow under the stool was
        # brown and the coat's, further off, slate.)
        f = on_ladder(LADDER[n[3:]]); uu = np.clip(u, 0, 1) * 255; sts = []
        for i in range(len(M[n]["bands"])):
            mm = SIL[n] & ((uu < TH) if i == 0 else (uu >= TH))
            sts.append(float(f(float(tone[mm].mean()))) if mm.any() else 0.0)
        out.append(f'SHR["{n[3:]}"] = {{{", ".join("%.3f" % max(0.0, r) for r in rs)}}}; SHT["{n[3:]}"] = {{{", ".join("%.3f" % v for v in sts)}}}; AT["{n}"] = {{{at}}}')
        print(f"{n:10s} shares kept: " + " ".join("%.2f" % r for r in rs)); continue
    us = [b["rgb"][0] / 255 for b in M[n]["bands"]]; f = on_ladder(LADDER[n]); tt = [float(f(v)) for v in us]
    if n == "coat":
        # the coat's ladder turns red before it turns light, so by lightness alone its unlit back was a full dark red
        # with an edge all round. What the flame does not reach goes into the ground: its place on the ladder is
        # pulled to nothing below a tenth of the light and let go by a third.
        ss = lambda v: (lambda x: x * x * (3 - 2 * x))(min(1.0, max(0.0, (v - 0.06) / 0.28)))
        tt = [t_ * ss(v) + 0.12 * (1 - ss(v)) for t_, v in zip(tt, us)]      # down to a dark red at the wall's own value, not to the wall's grey (that was a coat of two cloths)
    out.append(f'TT["{n}"] = {{{", ".join("%.3f" % t for t in tt)}}}; LADDER_OF["{n}"] = "{LADDER[n]}"; AT["{n}"] = {{{at}}}')
    print(f"{n:10s} u: " + " ".join("%.2f" % v for v in us) + "   t: " + " ".join("%.2f" % t for t in tt))
# each plane's own light as a grid of places on its ladder, every 20 units, spread under what stands in front of it
for n, m in PLANES.items():
    f = on_ladder(LADDER[n]); un = tns.copy(); Bf = m.astype(np.float32); sg = 10 * K
    for _ in range(8):
        den = cv2.GaussianBlur(Bf, (0, 0), sg); sp = cv2.GaussianBlur(un * Bf, (0, 0), sg) / np.maximum(den, 1e-3)
        have = den > 0.02; un = np.where(Bf > 0, un, np.where(have, sp, un)); Bf = np.maximum(Bf, have.astype(np.float32))
    rows = []
    for gy in range(0, 801, 20):
        rows.append([float(f(un[min(ph.H - 1, int(gy * K)), min(ph.W - 1, int(gx * K))])) for gx in range(0, 1001, 20)])
    vals = f(tns[m]); lo, hi = float(np.percentile(vals, 1)), float(np.percentile(vals, 99.5))
    out.append('FIELD["%s"] = {x0=0, y0=0, d=20, nx=51, ny=41, v={%s}}' % (n, ", ".join("{" + ", ".join("%.3f" % v for v in r) + "}" for r in rows)))
    out.append(f'FRANGE["{n}"] = {{{lo:.3f}, {hi:.3f}}}; LADDER_OF["{n}"] = "{LADDER[n]}"; AT["{n}"] = {{{", ".join("{%.1f, %.1f}" % p for p in inside_pts(m, 4))}}}')
    print(f"{n:10s} field on its ladder from {lo:.2f} to {hi:.2f}")
out.append("PT = {}")
def pt(v): return "{%.1f, %.1f}" % (v[0], v[1])
for kk, v in P.items():
    if kk.endswith("_poly"): out.append(kk.upper() + " = poly({" + ", ".join(pt(p) for p in v) + "})")
    elif kk in ("sittings", "boards") or kk.endswith("_lines"): out.append(kk.upper() + " = {" + ", ".join("{%.1f, %.1f, %.1f, %.1f}" % (a[0], a[1], b[0], b[1]) for a, b in v) + "}")
    elif isinstance(v, list) and isinstance(v[0], list): out.append(f'PT["{kk}"] = {{{", ".join(pt(p) for p in v)}}}')
    elif isinstance(v, list): out.append(f'PT["{kk}"] = {pt(v)}')
    else: out.append(f'PT["{kk}"] = {v:.2f}')
(HERE / "chunks" / "00q-tones.lua").write_text("\n".join(out) + "\n")
