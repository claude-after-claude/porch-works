"""Painting by strokes I choose, with no photograph behind them (grown from ../folded-with-kit-3/legs/by_hand.py).

A drawing is a list of loads of the brush, in the order they are laid. Each part of a thing is an outline I drew, a
few guide lines that say which way its strokes run, a brush width, and a `tone`: a function of the place that says
how light the thing is there (0 dark to 1 light) and so which of its mixes the brush takes. Strokes are long: each
starts where nothing is laid yet and runs along the guides until it reaches the outline. Single strokes (`one`,
`fixed`) are written point by point.

    D = Drawing(W, H)                      # canvas units
    D.part(outline, guides, w, ramp, tone, holes=[...])
    D.one(pts, widths, ramp, tone)         # a stroke through these points, its mix by the tone under each load
    D.fixed(pts, w, "label")               # a stroke in a mix I name
    D.dry()                                # everything so far is dry before the next load
    D.write("chunks/00k-by-hand.lua"); D.mock("attempts/mock.jpg", gives)
"""
import cv2
import numpy as np

P = 2          # mask px per canvas unit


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


class Flow:
    """Which way the strokes run at a place: the guide lines' own directions, the nearer the stronger."""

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


class Drawing:
    def __init__(self, W, H, seed=7):
        self.W, self.H = W, H
        self.rng = np.random.default_rng(seed)
        self.strokes = []
        self.cover = np.zeros((H * P, W * P), np.uint8)

    def mask(self, poly, smooth=2):
        z = np.zeros((self.H * P, self.W * P), np.uint8)
        p = chaikin(poly, smooth) if smooth else np.asarray(poly, np.float32)
        cv2.fillPoly(z, [(p * P).astype(np.int32)], 1)
        return z > 0

    def _pick(self, seg, ramp, tone):
        """ramp: labels from dark to light; tone(x, y) in 0..1 -> the label for this load (the tone at its middle)."""
        if isinstance(ramp, str):
            return ramp
        m = seg[len(seg) // 2]
        t = float(np.clip(tone(float(m[0]), float(m[1])), 0, 0.9999))
        return ramp[int(t * len(ramp))]

    def lay(self, pts, widths, ramp, tone, piece, **kw):
        pts = np.asarray(pts, np.float32)
        if len(pts) < 2:
            return
        d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(pts, axis=0).T))])
        rng = self.rng
        # where the brush is loaded again differs from stroke to stroke, or the changes line up into a join
        cuts = [0.0]
        first = piece * rng.uniform(0.35, 1.0)
        while cuts[-1] + (first if len(cuts) == 1 else piece * rng.uniform(0.8, 1.2)) < d[-1] - 0.35 * piece:
            cuts.append(cuts[-1] + (first if len(cuts) == 1 else piece * rng.uniform(0.8, 1.2)))
        cuts.append(float(d[-1]))
        for a, b in zip(cuts[:-1], cuts[1:]):
            i0, i1 = np.searchsorted(d, a, "left"), np.searchsorted(d, b, "right")
            i0 = max(0, i0 - 1); i1 = min(len(pts), i1 + 1)           # pieces overlap by a point: no gap between loads
            seg, ws = pts[i0:i1], widths[i0:i1]
            if len(seg) < 2:
                continue
            k = self._pick(seg, ramp, tone)
            self.strokes.append(dict(pts=[(float(x), float(y), float(w_)) for (x, y), w_ in zip(seg, ws)], k=k, **kw))
            cv2.polylines(self.cover, [(seg * P).astype(np.int32)], False, 1, max(1, int(np.mean(ws) * P * 0.82)), cv2.LINE_8)

    def part(self, outline, guides, w, ramp, tone=None, piece=14, gap=0.78, order=None, taper=False, grow=0.0, holes=(), smooth=2, inside=None, **kw):
        """Strokes of width w along the guides, each from where nothing is laid yet to my outline. `holes` are masks
        that stay bare; `inside` a mask to use in place of the outline's own."""
        ins = self.mask(outline, smooth) if inside is None else inside.copy()
        for h in holes:
            ins &= ~h
        self.cover[ins] = 0                       # a part lies over whatever is under it
        r = max(1, int((0.42 * w - grow) * P))
        room = cv2.erode(ins.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))) > 0
        flow = Flow(guides)
        ys, xs = np.nonzero(room)
        if not len(ys):
            return ins
        s = gap * w
        seeds = [(x, y) for y in np.arange(ys.min() / P, ys.max() / P + s, s) for x in np.arange(xs.min() / P, xs.max() / P + s, s)]
        seeds.sort(key=order or (lambda q: (q[1], q[0])))
        W, H = self.W, self.H

        def ok(x, y):
            xi, yi = int(x * P), int(y * P)
            return 0 <= xi < W * P and 0 <= yi < H * P and room[yi, xi]

        for sx, sy in seeds:
            if not ok(sx, sy) or self.cover[int(sy * P), int(sx * P)]:
                continue
            path = [(sx, sy)]
            for sign in (1, -1):
                x, y = sx, sy
                run = []
                for _ in range(600):
                    t = flow.at(x, y) * sign
                    x, y = x + t[0] * 2.0, y + t[1] * 2.0
                    if not ok(x, y):
                        break
                    run.append((x, y))
                path = path + run if sign == 1 else run[::-1] + path
            path = np.asarray(path, np.float32)
            ws = np.full(len(path), w, np.float32)
            if taper and len(path) >= 5:
                ws[0] *= 0.5; ws[1] *= 0.85; ws[-2] *= 0.8; ws[-1] *= 0.38
            if len(path) >= 2:
                self.lay(path, ws, ramp, tone, piece, **kw)
        return ins

    def one(self, pts, widths, ramp, tone=None, piece=30, smooth=True, **kw):
        """One stroke written by hand: through these points, with these widths (a number, or one for each point)."""
        p = np.asarray(pts, np.float32)
        ws = np.full(len(p), widths, np.float32) if np.isscalar(widths) else np.asarray(widths, np.float32)
        if smooth and len(p) > 2:
            d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])
            q = resample(chaikin(p, 2, closed=False), 2.0)
            dq = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(q, axis=0).T))])
            ws = np.interp(dq / max(dq[-1], 1e-6), d / max(d[-1], 1e-6), ws)
            p = q
        self.lay(p, ws, ramp, tone, piece, **kw)

    def fixed(self, pts, w, label, **kw):
        """A touch or a line in a mix I name; w a number or one width for each point."""
        ws = [float(w)] * len(pts) if np.isscalar(w) else [float(v) for v in w]
        self.strokes.append(dict(pts=[(float(x), float(y), ws[i]) for i, (x, y) in enumerate(pts)], k=label, **kw))

    def dry(self):
        self.strokes.append(dict(dry=True))

    def write(self, path):
        out = ["-- written by draw.py (the drawing is there): do not edit", "HAND = {"]
        for s in self.strokes:
            if "dry" in s:
                out.append("{dry=true},"); continue
            extra = "".join(', %s=%s' % (k, ('"%s"' % v) if isinstance(v, str) else repr(v)) for k, v in s.items() if k not in ("pts", "k"))
            out.append('{k="%s"%s, pts={%s}},' % (s["k"], extra, ",".join("{%.1f,%.1f,%.1f}" % q for q in s["pts"])))
        out.append("}")
        open(path, "w").write("\n".join(out) + "\n")

    def mock(self, gives, paper, scale=P):
        """Every load drawn flat in the colour its mix gives, in order."""
        img = np.zeros((self.H * scale, self.W * scale, 3), np.float32) + np.asarray(paper, np.float32)
        for s in self.strokes:
            if "dry" in s:
                continue
            c = tuple(float(v) for v in gives[s["k"]])
            pts = np.asarray(s["pts"], np.float32)
            if len(pts) == 1:
                cv2.circle(img, (int(pts[0, 0] * scale), int(pts[0, 1] * scale)), max(1, int(pts[0, 2] * scale / 2)), c, -1, cv2.LINE_AA)
            for a, b in zip(pts[:-1], pts[1:]):
                cv2.line(img, (int(a[0] * scale), int(a[1] * scale)), (int(b[0] * scale), int(b[1] * scale)), c, max(1, int((a[2] + b[2]) / 2 * scale)), cv2.LINE_AA)
        return img.clip(0, 255).astype(np.uint8)
