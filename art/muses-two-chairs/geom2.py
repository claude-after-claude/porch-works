# muse-spark's two chairs, SECOND BUILD: as geom.py, and also every wooden part as a MEMBER to be drawn with the
# brush along its length, the far chair a little racked, a hand's width wiped from its rail, and footprints.
#   python3 geom2.py mock out.png ['{"E":[...],...}']     a flat-tone mock, a second to make
#   python3 geom2.py lua > chunks-2/00b-the-chairs.lua       the same geometry for the easel
# World, in metres: x out from the house wall (west, the open side, on my right), y along the porch away from me
# (I look south), z up. The wall is the plane x = 0, the boards z = 0, the porch's edge x = DEPTH.
import numpy as np, sys, json
from PIL import Image, ImageDraw

A = json.loads(sys.argv[3]) if len(sys.argv) > 3 else {}
W, H = 1000, 1250
F = A.get("F", 1100.0); PY = A.get("PY", 625)
E = np.array(A.get("E", [1.25, 0.3, 1.45])); T = np.array(A.get("T", [0.5, 2.3, 0.62]))
DEPTH = A.get("DEPTH", 1.75); YEND = A.get("YEND", 6.5)
# near chair: square to the wall, as it was put. far chair: the one that was sat in, pulled out a little and turned
# toward the other, as it was left.
CHAIRS = {"near": dict(c=(0.42, A.get("C1", 1.80)), a=np.radians(A.get("A1", 4))),
          "far": dict(c=(0.50, A.get("C2", 2.62)), a=np.radians(A.get("A2", -13)), rack=0.022)}
CHAIRS["near"]["rack"] = 0.004
# where they stood up and the way they went: toward where I stand. x, y, heading; left foot nearer the wall.
PRINTS = [(0.86, 2.45, (0.30, -0.95)), (1.10, 2.00, (0.14, -0.99)), (1.00, 1.42, (0.14, -0.99)), (1.26, 0.86, (0.14, -0.99))]
f = T - E; f /= np.linalg.norm(f); r = np.cross(f, [0, 0, 1]); r /= np.linalg.norm(r); u = np.cross(r, f)

def P(p):
    d = np.array(p, float) - E; zc = d @ f
    return (W / 2 + F * (d @ r) / zc, PY - F * (d @ u) / zc)

HZ = P(E + np.array([f[0], f[1], 0]) * 50)[1]

def clipped(pts):
    # a world polygon cut by a plane just in front of the eye, then projected
    pts = [np.array(p, float) for p in pts]; out = []
    for i in range(len(pts)):
        a, b = pts[i], pts[(i + 1) % len(pts)]; da, db = (a - E) @ f - 0.08, (b - E) @ f - 0.08
        if da > 0: out.append(a)
        if (da > 0) != (db > 0): out.append(a + (b - a) * (da / (da - db)))
    return [P(q) for q in out]

BIG = {"FLOOR": [(0, E[1] - 2, 0), (DEPTH, E[1] - 2, 0), (DEPTH, YEND, 0), (0, YEND, 0)],
       "WALL": [(0, E[1] - 2, 0), (0, YEND, 0), (0, YEND, 5), (0, E[1] - 2, 5)]}

# a chair in its own frame: x forward (the way it faces), y to its left... here simply: lx from the back to the
# front, ly across, lz up, origin at the middle of the seat on the floor.
SD, SW, SH = 0.44, 0.44, 0.45        # seat depth, width, height
LEG = 0.04

def box(lx0, lx1, ly0, ly1, z0, z1, lean=0.0, side=0.0):
    # eight corners; `lean` moves the top face back (toward -lx) by that much, `side` moves it along ly (a racked back)
    c = []
    for z, dx, dy in ((z0, 0.0, 0.0), (z1, -lean, side)):
        for (x, y) in ((lx0, ly0), (lx1, ly0), (lx1, ly1), (lx0, ly1)): c.append((x + dx, y + dy, z))
    return np.array(c)

BT = 0.93; LEAN = 0.075
def chair_parts(rack=0.0):
    X0, X1, Y0, Y1 = -SD / 2, SD / 2, -SW / 2, SW / 2
    p = []
    def add(name, b, kind="wood"): p.append((name, b, kind))
    def leg(nm, lx, ly): add(nm, box(lx, lx + LEG, ly, ly + LEG, 0, SH - 0.03))
    AZ0, AZ1 = SH - 0.10, SH - 0.03
    # far side first (the far side of a chair is the larger ly: I stand at the smaller y)
    leg("leg-bf", X0, Y1 - LEG); leg("leg-ff", X1 - LEG, Y1 - LEG)
    add("stretcher-f", box(X0 + LEG, X1 - LEG, Y1 - 0.03, Y1 - 0.01, 0.17, 0.20))
    add("apron-far", box(X0 + LEG, X1 - LEG, Y1 - 0.03, Y1 - 0.005, AZ0, AZ1))
    add("apron-back", box(X0 + 0.005, X0 + 0.03, Y0 + LEG, Y1 - LEG, AZ0, AZ1))
    add("stretcher-front", box(X1 - 0.03, X1 - 0.01, Y0 + LEG, Y1 - LEG, 0.24, 0.27))
    leg("leg-bn", X0, Y0); leg("leg-fn", X1 - LEG, Y0)
    add("stretcher-n", box(X0 + LEG, X1 - LEG, Y0 + 0.01, Y0 + 0.03, 0.17, 0.20))
    add("apron-near", box(X0 + LEG, X1 - LEG, Y0 + 0.005, Y0 + 0.03, AZ0, AZ1))
    add("apron-front", box(X1 - 0.03, X1 - 0.005, Y0 + LEG, Y1 - LEG, AZ0, AZ1))
    # the back: two posts leaning back, four slats, a top rail; racked a little to one side on the chair that was left
    add("post-f", box(X0, X0 + LEG, Y1 - LEG, Y1, SH - 0.05, BT, LEAN, rack))
    for k in range(4):
        y = Y0 + 0.075 + k * 0.083
        add("slat%d" % (3 - k), box(X0 + 0.008, X0 + 0.026, Y1 - (y - Y0) - 0.045, Y1 - (y - Y0), SH + 0.03, BT - 0.07, LEAN * 0.8, rack * 0.85))
    add("post-n", box(X0, X0 + LEG, Y0, Y0 + LEG, SH - 0.05, BT, LEAN, rack))
    add("rail", box(X0 - LEAN + 0.004, X0 - LEAN + 0.032, Y0 - 0.005 + rack, Y1 + 0.005 + rack, BT - 0.075, BT + 0.005))
    add("seat", box(X0 - 0.005, X1 + 0.012, Y0 - 0.008, Y1 + 0.008, SH - 0.03, SH))
    add("cushion", box(X0 + 0.035, X1 - 0.01, Y0 + 0.02, Y1 - 0.02, SH, SH + 0.055), "cushion")
    return p

FACES = [(0, 1, 2, 3), (4, 7, 6, 5), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)]   # outward normals

def world(b, ch):
    ca, sa = np.cos(ch["a"]), np.sin(ch["a"])
    # the chair faces +x (west) when a = 0
    x = ch["c"][0] + b[:, 0] * ca - b[:, 1] * sa
    y = ch["c"][1] + b[:, 0] * sa + b[:, 1] * ca
    return np.stack([x, y, b[:, 2]], 1)

def faces_of(bw):
    out = []
    for fc in FACES:
        q = bw[list(fc)]
        n = -np.cross(q[1] - q[0], q[2] - q[1]); n /= np.linalg.norm(n)
        if n @ (E - q.mean(0)) <= 0: continue
        cls = "top" if n[2] > 0.7 else ("west" if n[0] > 0.45 else "dark")
        out.append((cls, [P(v) for v in q]))
    return out

def all_parts():
    res = []
    for cname in ("far", "near"):
        ch = CHAIRS[cname]
        for name, b, kind in chair_parts(ch.get('rack', 0.0)):
            bw = world(b, ch)
            res.append((cname, name, kind, faces_of(bw)))
    return res

def member_of(aw, bw, corners_w, orient):
    a, b = np.array(P(aw)), np.array(P(bw))
    d = b - a; L = np.linalg.norm(d); uu = d / L; n = np.array([-uu[1], uu[0]])
    offs = [(np.array(P(c)) - a) @ n for c in corners_w]
    mid = (max(offs) + min(offs)) / 2; w = max(offs) - min(offs)
    a, b = a + n * mid, b + n * mid
    mw = (np.array(aw) + np.array(bw)) / 2
    q = np.array(P(mw + np.array([0.03, 0, 0]))) - np.array(P(mw))
    return dict(a=a, b=b, w=w, orient=orient, west=1 if q @ n > 0 else -1, down=1 if n[1] > 0 else -1)

def all_members():
    res = []
    for cname in ("far", "near"):
        ch = CHAIRS[cname]
        for name, b, kind in chair_parts(ch.get("rack", 0.0)):
            if kind != "wood": continue
            bw = world(b, ch)
            if name == "seat":
                # its two seen edges: the front one, which faces the sky, and the one toward me
                res.append((cname, "seat-front", member_of((bw[1] + bw[5]) / 2, (bw[2] + bw[6]) / 2, bw[[1, 5, 6, 2]], "y")))
                res.append((cname, "seat-near", member_of((bw[0] + bw[4]) / 2, (bw[1] + bw[5]) / 2, bw[[0, 1, 5, 4]], "x")))
                continue
            ends = {"v": (bw[[0, 1, 2, 3]].mean(0), bw[[4, 5, 6, 7]].mean(0)), "x": (bw[[0, 3, 4, 7]].mean(0), bw[[1, 2, 5, 6]].mean(0)), "y": (bw[[0, 1, 4, 5]].mean(0), bw[[2, 3, 6, 7]].mean(0))}
            o = max(ends, key=lambda k: np.linalg.norm(ends[k][1] - ends[k][0]))
            res.append((cname, name, member_of(ends[o][0], ends[o][1], bw, o)))
    return res

def wipe_pts():
    # a hand's width of the far chair's rail, at the end toward me, where they held on to get up
    ch = CHAIRS["far"]; X0, Y0 = -SD / 2, -SW / 2; r = ch["rack"]
    b = np.array([(X0 - LEAN + 0.004, Y0 - 0.005 + r + 0.035, BT + 0.005), (X0 - LEAN + 0.032, Y0 - 0.005 + r + 0.035, BT + 0.005),
                  (X0 - LEAN + 0.032, Y0 - 0.005 + r + 0.15, BT + 0.005), (X0 - LEAN + 0.004, Y0 - 0.005 + r + 0.15, BT + 0.005)])
    return [P(v) for v in world(b, ch)]

SIDES = ["L", "R", "L", "R"]      # the left foot is the one nearer the wall, going toward me
def bare_foot(pr, side, n=22):
    # a bare foot's print: heel, the outer edge, the ball, five toes. Big toe on the inside.
    x, y, (hx, hy) = pr; L = np.hypot(hx, hy); hx, hy = hx / L, hy / L
    mx, my = -hy, hx
    if (mx > 0) != (side == "L"): mx, my = -mx, -my          # medial: toward +x (west) for the left foot
    def ell(al, me, ra, rb): return [(x + hx * (al + ra * np.cos(t)) + mx * (me + rb * np.sin(t)), y + hy * (al + ra * np.cos(t)) + my * (me + rb * np.sin(t)), 0) for t in np.linspace(0, 2 * np.pi, n, endpoint=False)]
    pads = [ell(-0.085, 0.0, 0.040, 0.032), ell(-0.020, -0.022, 0.052, 0.017), ell(0.045, 0.005, 0.038, 0.047)]
    toes = [(0.105, 0.030, 0.015), (0.113, 0.004, 0.0095), (0.107, -0.014, 0.0085), (0.097, -0.030, 0.008), (0.084, -0.043, 0.0075)]
    tw = [((x + hx * al + mx * me, y + hy * al + my * me, 0), r) for al, me, r in toes]
    return pads, tw

def print_shape(pr, n=20):
    x, y, (hx, hy) = pr; L = np.hypot(hx, hy); hx, hy = hx / L, hy / L; nx, ny = -hy, hx
    out = []
    for cen, ra, rb in ((0.045, 0.088, 0.048), (-0.098, 0.046, 0.040)):
        out.append([(x + hx * (cen + ra * np.cos(t)) + nx * rb * np.sin(t), y + hy * (cen + ra * np.cos(t)) + ny * rb * np.sin(t), 0) for t in np.linspace(0, 2 * np.pi, n, endpoint=False)])
    return out

def cushion_frame(cname):
    ch = CHAIRS[cname]; return ch["c"], ch["a"], SH + 0.055

if sys.argv[1] == "mock":
    im = Image.new("RGB", (W, H), (20, 20, 24)); d = ImageDraw.Draw(im)
    def quad(pts, c):
        # clip against a plane just in front of the eye, then project
        pts = [np.array(p, float) for p in pts]; out = []
        for i in range(len(pts)):
            a, b = pts[i], pts[(i + 1) % len(pts)]; da, db = (a - E) @ f - 0.08, (b - E) @ f - 0.08
            if da > 0: out.append(a)
            if (da > 0) != (db > 0): out.append(a + (b - a) * (da / (da - db)))
        if len(out) >= 3: d.polygon([P(p) for p in out], fill=c)
    Y0F = E[1] - 2
    for yy in range(0, int(HZ) + 1):
        t = yy / max(HZ, 1)
        for xx in range(0, W, 8):
            s = xx / W; c = (int(96 + 70 * t + 30 * t * s), int(112 + 62 * t + 10 * t * s), int(150 + 24 * t)); d.rectangle([xx, yy, xx + 8, yy], fill=c)
    d.rectangle([0, HZ, W, H], fill=(28, 34, 36))
    quad([(14, Y0F + 2, 0), (14, 90, 0), (14, 90, 3.4), (14, Y0F + 2, 3.4)], (26, 31, 34))
    # the boards, lighter into the distance
    for y0 in np.arange(Y0F, YEND, 0.14):
        v = min(1.0, (y0 - Y0F) / 7.0); c = (int(74 + 46 * v), int(82 + 48 * v), int(100 + 50 * v))
        quad([(0, y0, 0), (DEPTH, y0, 0), (DEPTH, y0 + 0.13, 0), (0, y0 + 0.13, 0)], c)
    quad([(DEPTH, Y0F, 0), (DEPTH, YEND, 0), (DEPTH, YEND, -0.3), (DEPTH, Y0F, -0.3)], (24, 24, 28))
    for pr in PRINTS:
        pass
    for pr, side in zip(PRINTS, SIDES):
        pads, toes = bare_foot(pr, side)
        for sh in pads: quad(sh, (50, 55, 68))
        for cw, rt in toes: quad([(cw[0] + rt * np.cos(t), cw[1] + rt * np.sin(t), 0) for t in np.linspace(0, 6.283, 10, endpoint=False)], (50, 55, 68))
    for z0 in np.arange(0, 5, 0.14):
        v = int(50 - 2 * z0); quad([(0, Y0F, z0), (0, YEND, z0), (0, YEND, z0 + 0.13), (0, Y0F, z0 + 0.13)], (v, v, v + 9))
    for cname in ("far", "near"):
        (cx, cy), a, _ = cushion_frame(cname)
        quad([(cx - 0.36, cy - 0.3, 0), (cx + 0.27, cy - 0.3, 0), (cx + 0.27, cy + 0.3, 0), (cx - 0.36, cy + 0.3, 0)], (56, 62, 78))
    WOOD = dict(top=(104, 112, 130), west=(54, 54, 62), dark=(31, 30, 36))
    CUSH = dict(near=dict(top=(132, 136, 144), west=(84, 72, 54), dark=(58, 50, 40)),
                far=dict(top=(108, 86, 54), west=(84, 68, 44), dark=(58, 48, 34)))
    for cname, name, kind, faces in all_parts():
        for cls, pts in faces:
            d.polygon(pts, fill=(CUSH[cname] if kind == "cushion" else WOOD)[cls])
    d.polygon(wipe_pts(), fill=(31, 30, 36))
    for cname, name, m in all_members(): d.line([tuple(m['a']), tuple(m['b'])], fill=(200, 60, 60) if A.get('show_members') else (31, 30, 36), width=1)
    im.save(sys.argv[2])
    print("horizon row", round(HZ), {n: [round(v) for v in P((cushion_frame(n)[0][0], cushion_frame(n)[0][1], SH + 0.055))] for n in CHAIRS})
else:
    L = []
    L.append("-- written by geom.py; do not edit by hand. Where I stand, and every seen face of both chairs, far to near.")
    L.append("EX, EY, EZ, F, PY = %.4f, %.4f, %.4f, %.1f, %.1f" % (E[0], E[1], E[2], F, PY))
    L.append("FV = {%.6f, %.6f, %.6f}; RV = {%.6f, %.6f, %.6f}; UV = {%.6f, %.6f, %.6f}" % (*f, *r, *u))
    L.append("HZ, DEPTH = %.2f, %.3f" % (HZ, DEPTH))
    L.append("YEND = %.3f" % YEND)
    for k, v in BIG.items(): L.append("%s_PTS = {%s}" % (k, ", ".join("{%.2f, %.2f}" % q for q in clipped(v))))
    L.append("WIPE_PTS = {%s}" % ", ".join("{%.2f, %.2f}" % q for q in wipe_pts()))
    L.append("PRINTS = {%s}" % ", ".join("{%.3f, %.3f, %.4f, %.4f}" % (x, y, hx / np.hypot(hx, hy), hy / np.hypot(hx, hy)) for x, y, (hx, hy) in PRINTS))
    L.append("PRINT_SHAPES = {%s}" % ", ".join("{%s}" % ", ".join("{%.2f, %.2f}" % P(v) for v in sh) for pr in PRINTS for sh in print_shape(pr, 28)))
    L.append("FEET = {")
    for pr, side in zip(PRINTS, SIDES):
        pads, toes = bare_foot(pr, side)
        c = np.array([pr[0], pr[1], 0.0]); h = np.array([pr[2][0], pr[2][1], 0.0]); h /= np.linalg.norm(h)
        a0, a1 = np.array(P(c - h * 0.1)), np.array(P(c + h * 0.1)); sc = np.linalg.norm(np.array(P(c + np.array([0.05, 0, 0]))) - np.array(P(c - np.array([0.05, 0, 0])))) / 0.1
        L.append("  {angle=%.4f, sc=%.1f, pads={%s}, toes={%s}}," % (np.arctan2(a1[1] - a0[1], a1[0] - a0[0]), sc,
            ", ".join("{%s}" % ", ".join("{%.2f, %.2f}" % P(v) for v in pad) for pad in pads),
            ", ".join("{%.2f, %.2f, %.2f}" % (*P(cw), r * sc) for cw, r in toes)))
    L.append("}")
    L.append("MEMBERS = {")
    for cname, name, m in all_members():
        L.append('  {chair="%s", name="%s", a={%.2f, %.2f}, b={%.2f, %.2f}, w=%.2f, orient="%s", west=%d, down=%d},' % (cname, name, m["a"][0], m["a"][1], m["b"][0], m["b"][1], m["w"], m["orient"], m["west"], m["down"]))
    L.append("}")
    L.append("PARTS = {")
    for cname, name, kind, faces in all_parts():
        fs = ", ".join('{cls="%s", pts={%s}}' % (cls, ", ".join("{%.2f, %.2f}" % p for p in pts)) for cls, pts in faces)
        L.append('  {chair="%s", name="%s", kind="%s", faces={%s}},' % (cname, name, kind, fs))
    L.append("}")
    for cname in CHAIRS:
        (cx, cy), a, z = cushion_frame(cname)
        L.append('CUSHION_%s = {cx=%.4f, cy=%.4f, a=%.5f, z=%.4f, x0=%.4f, x1=%.4f, hw=%.4f}' % (cname.upper(), cx, cy, a, z, -SD / 2 + 0.035, SD / 2 - 0.01, SW / 2 - 0.02))
    print("\n".join(L))
