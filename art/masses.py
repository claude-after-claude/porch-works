#!/usr/bin/env python3
"""Tone masses measured off a photograph: the shared tool (first used for art/from-looking/the-dance, 17 Dec 2026).

A painting's own script does three things and this does the rest:

    from masses import Photo, measure, lua_lines         # sys.path.insert(0, "<...>/art") first
    ph = Photo(HERE / "ref.jpg")                          # canvas units: 1000 across the photograph's width
    SIL = {"arm": ph.biggest(ph.clean(ph.flesh() & ph.box(95, 290, 292, 560))), ...}     # 1. each part's outline
    PARTS = {"arm": dict(s=2.5, t=[160, 176, 190, 204], eps=1.3, a=20), ...}             # 2. how many tones, how simple
    M = measure(ph, SIL, PARTS, ORDER, HERE)              # 3. writes masses.json, mock-masses.jpg, ref-masses-<part>.jpg
    (HERE / "chunks" / "00m-masses.lua").write_text("\\n".join(lua_lines(M, sharp={"cloth"})))

Outlines: `ph.flesh()` (redder than any wall), `ph.dark(t)`, `ph.light(t)`, `ph.region(pts)` for what you draw by hand,
combined with & | ~. Colour fails where the ground is the same colour (draw that edge), where the camera burned skin
white (use light()), and where dark cloth is in the sun (dark-ish and not flesh).

A part: s = blur in units before thresholding (inside the part only), t = luminance thresholds (or n = how many tones,
in equal steps of lightness between the part's own 4th and 96th percentile), eps = how far a
simplified edge may stray, a = smallest shape kept (square units), oeps = eps for the outline if different.
Limbs want many close thresholds: where the tone jumps they fall together and the edge is hard, where a form turns
slowly they spread and it is soft. A head wants five and a small blur (0.5) so the brow and the eye survive.

    masses.py render out.jpg x0 y0 x1 y1 scale part [part ...]     (run in the painting's folder; needs ref photo name
                                                                    in masses.json) the photograph beside the masses

In the easel: `art/masses.lua` is a step file with `part()`, `masses()` and `axis()`; put it after the generated masks.
Run with `art/mm <script>` (and `art/mm render ...`): it supplies opencv, numpy and pillow through uv.
"""
import json
import sys
from pathlib import Path

import cv2
import numpy as np


class Photo:
    def __init__(self, path, units=1000):
        self.path = Path(path)
        self.im = cv2.imread(str(path)); assert self.im is not None, path
        self.K = self.im.shape[1] / units
        self.H, self.W = self.im.shape[:2]
        self.B, self.G, self.R = [self.im[..., i].astype(np.float32) for i in range(3)]
        self.LUM = 0.3 * self.R + 0.59 * self.G + 0.11 * self.B

    def region(self, pts):
        m = np.zeros((self.H, self.W), np.uint8); cv2.fillPoly(m, [np.array([(x * self.K, y * self.K) for x, y in pts], np.int32)], 255); return m > 0

    def box(self, x0, y0, x1, y1): return self.region([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])

    def blur(self, a, s): return cv2.GaussianBlur(a, (0, 0), s * self.K)

    def flesh(self, rb=50, rg=26, rmin=90, s=0.8):
        R, G, B = self.blur(self.R, s), self.blur(self.G, s), self.blur(self.B, s)
        return (R - B > rb) & (R - G > rg) & (R > rmin)

    def dark(self, t, s=0.8): return self.blur(self.LUM, s) < t

    def light(self, t, s=0.8): return self.blur(self.LUM, s) > t

    def redder(self, t, s=0.7): return self.blur(self.R, s) - self.blur(self.G, s) > t      # lips, a red shirt

    def clean(self, m, o=2, c=4):
        """open by o units (drop specks and thin bridges), then close by c (fill notches)"""
        m = m.astype(np.uint8) * 255; K = self.K
        if o: m = cv2.morphologyEx(m, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(o * K) | 1, int(o * K) | 1)))
        if c: m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(c * K) | 1, int(c * K) | 1)))
        return m > 0

    def biggest(self, m, n=1):
        cs, _ = cv2.findContours(m.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        cs = sorted(cs, key=cv2.contourArea, reverse=True)[:n]
        out = np.zeros((self.H, self.W), np.uint8); cv2.drawContours(out, cs, -1, 255, -1); return out > 0

    def polys(self, m, eps, min_area):
        """Every boundary of the mask, outer ones and holes, each with its nesting depth (0 outer, 1 a hole, 2 an island in it...)."""
        cs, hier = cv2.findContours(m.astype(np.uint8), cv2.RETR_TREE, cv2.CHAIN_APPROX_NONE)
        out = []
        if hier is None: return out
        def depth(i):
            d = 0
            while hier[0][i][3] >= 0: i = hier[0][i][3]; d += 1
            return d
        dropped = set(); K = self.K
        for i in sorted(range(len(cs)), key=depth):
            if hier[0][i][3] in dropped or cv2.contourArea(cs[i]) < min_area * K * K: dropped.add(i); continue
            ap = cv2.approxPolyDP(cs[i], eps * K, True)[:, 0, :]
            if len(ap) < 3: dropped.add(i); continue
            out.append({"depth": depth(i), "pts": [(round(float(q[0]) / K, 1), round(float(q[1]) / K, 1)) for q in ap]})
        return out

    def fill(self, img, ps, rgb):
        if ps: cv2.fillPoly(img, [np.array([(x * self.K, y * self.K) for x, y in q["pts"]], np.int32) for q in ps], (rgb[2], rgb[1], rgb[0]), lineType=cv2.LINE_AA)   # even-odd: holes stay holes


def measure(ph, SIL, PARTS, ORDER, out_dir, mock_box=None, flat=None):
    """flat: {name: (mask, (r, g, b))} extra one-colour shapes (lips) drawn last; they go in the json with no bands."""
    out_dir = Path(out_dir); out = {"_photo": ph.path.name}
    mock = cv2.GaussianBlur(ph.im, (0, 0), 6 * ph.K); K = ph.K
    for name in ORDER:
        sil = SIL[name]; P = PARTS[name]
        w = ph.blur(sil.astype(np.float32), P["s"]); Ls = np.where(sil, ph.blur(ph.LUM * sil, P["s"]) / np.maximum(w, 1e-3), 0)      # blurred inside the part only
        part = {"outline": ph.polys(sil, P.get("oeps", P["eps"]), 30), "bands": []}
        if "t" not in P:                                       # n tones in equal steps of lightness between the part's own dark and light
            lo_, hi_ = np.percentile(Ls[sil], [P.get("p_lo", 4), P.get("p_hi", 96)]); P = dict(P, t=[round(float(v)) for v in np.linspace(lo_, hi_, P["n"] + 1)[1:-1]])
        edges = [-1] + list(P["t"]) + [999]
        for i in range(len(edges) - 1):
            lo, hi = edges[i], edges[i + 1]
            inband = sil & (Ls >= lo) & (Ls < hi)
            col = [int(round(float(c[inband].mean()))) if inband.any() else 0 for c in (ph.R, ph.G, ph.B)]
            ps = part["outline"] if i == 0 else ph.polys(ph.clean(sil & (Ls >= lo), 1, 1), P["eps"], P["a"])      # nested: everything at least this light
            part["bands"].append({"from": lo, "rgb": col, "polys": ps, "share": round(float(inband.sum()) / max(1, sil.sum()), 3)})
            ph.fill(mock, ps, col)
        out[name] = part
        ys, xs = np.where(sil); x0, x1, y0, y1 = max(0, xs.min() - 20), xs.max() + 20, max(0, ys.min() - 20), ys.max() + 20
        crop = ph.im[y0:y1, x0:x1].copy(); S = min(6.0, 1100 / max(crop.shape[:2])); crop = cv2.resize(crop, None, fx=S, fy=S, interpolation=cv2.INTER_LANCZOS4)
        cols = [(255, 255, 0), (0, 255, 255), (255, 0, 255), (0, 255, 0), (255, 128, 0)]
        for i, b in enumerate(part["bands"]):
            for q in b["polys"]:
                cv2.polylines(crop, [np.array([((x * K - x0) * S, (y * K - y0) * S) for x, y in q["pts"]], np.int32)], True, cols[i % 5], 1, cv2.LINE_AA)
        cv2.imwrite(str(out_dir / f"ref-masses-{name}.jpg"), crop, [cv2.IMWRITE_JPEG_QUALITY, 88])
        print(f"{name:8s} outline {sum(len(q['pts']) for q in part['outline']):3d} pts;", "  ".join(f"L>={b['from']}: {tuple(b['rgb'])} {b['share']:.2f} ({len(b['polys'])})" for b in part["bands"]))
    for name, (m, rgb) in (flat or {}).items():
        out[name] = {"outline": ph.polys(m, 0.6, 4), "bands": [], "rgb": list(rgb)}; ph.fill(mock, out[name]["outline"], rgb)
        print(f"{name:8s} {len(out[name]['outline'])} flat shapes")
    (out_dir / "masses.json").write_text(json.dumps(out))
    x0, y0, x1, y1 = [int(v * K) for v in (mock_box or (0, 0, 1000, ph.H / K))]
    side = np.concatenate([ph.im[y0:y1, x0:x1], np.full((y1 - y0, 12, 3), 255, np.uint8), mock[y0:y1, x0:x1]], axis=1)
    cv2.imwrite(str(out_dir / "mock-masses.jpg"), cv2.resize(side, None, fx=1960 / side.shape[1], fy=1960 / side.shape[1], interpolation=cv2.INTER_AREA), [cv2.IMWRITE_JPEG_QUALITY, 88])
    return out


def lua_lines(M, sharp=()):
    """Masks for the easel. MSO[part]: the outline. MSR[part][k]: everything at least as light as tone k (k >= 2), holes
    kept. MSC[part]: each tone's measured colour, for reference. Parts named in `sharp` keep their corners."""
    def pts(p): return "{" + ", ".join("{%g, %g}" % (x, y) for x, y in p) + "}"
    def mask(ps, smooth):
        if not ps: return None
        expr = None
        for d in sorted({q["depth"] for q in ps}):
            u = " + ".join(f'poly({pts(q["pts"])}{", true" if smooth else ""})' for q in ps if q["depth"] == d)
            expr = f"({u})" if expr is None else (f"({expr} - ({u}))" if d % 2 else f"({expr} + ({u}))")
        return expr
    out = ["-- written by art/masses.py; do not edit. Tone masses measured off the photograph.", "MSO = MSO or {}; MSR = MSR or {}; MSC = MSC or {}"]
    for n, part in M.items():
        if n.startswith("_"): continue
        if not part["bands"]:
            out.append(f'MSO["{n}"] = {mask(part["outline"], True) or "rect(0, 0, 0, 0)"}'); continue
        out.append(f'MSO["{n}"] = {mask(part["outline"], n not in sharp)}; MSR["{n}"] = {{}}; MSC["{n}"] = {{{", ".join("{%d, %d, %d}" % tuple(b["rgb"]) for b in part["bands"])}}}')
        for k, b in enumerate(part["bands"]):
            if k: out.append(f'MSR["{n}"][{k + 1}] = {mask(b["polys"], True) or "rect(0, 0, 0, 0)"}')
    return out


def render(out, box, S, parts, folder="."):
    from PIL import Image, ImageDraw
    folder = Path(folder); d = json.loads((folder / "masses.json").read_text())
    x0, y0, x1, y1 = box; W = int((x1 - x0) * S); H = int((y1 - y0) * S)
    im = Image.new("RGB", (W * 2 + 10, H), (190, 170, 150)); dr = ImageDraw.Draw(im)
    ref = Image.open(folder / d["_photo"]).convert("RGB"); k = ref.width / 1000
    im.paste(ref.crop((int(x0 * k), int(y0 * k), int(x1 * k), int(y1 * k))).resize((W, H), Image.LANCZOS), (0, 0))
    for n in parts:
        prev = None
        for b in d[n]["bands"]:
            for q in sorted(b["polys"], key=lambda q: q["depth"]):       # a hole is drawn in the tone under it
                dr.polygon([(W + 10 + (x - x0) * S, (y - y0) * S) for x, y in q["pts"]], fill=tuple(b["rgb"]) if q["depth"] % 2 == 0 else prev)
            prev = tuple(b["rgb"])
        if not d[n]["bands"]:
            for q in d[n]["outline"]: dr.polygon([(W + 10 + (x - x0) * S, (y - y0) * S) for x, y in q["pts"]], fill=tuple(d[n].get("rgb", (199, 110, 97))))
    im.save(out, quality=90)


if __name__ == "__main__":
    if len(sys.argv) > 7 and sys.argv[1] == "render":
        render(sys.argv[2], tuple(map(int, sys.argv[3:7])), float(sys.argv[7]), sys.argv[8:])
    else:
        print(__doc__)
