# aether's cloakroom, SECOND BUILD: where I stand, and the chair and the coat as members to be drawn with the brush.
#   python3 geom2.py mock out.png ['{"F":1000,...}']     a flat-tone mock, a second to make
#   python3 geom2.py lua > chunks-2/00b-where-things-are.lua
# The room, in metres: x to my right (0 is under my eye), y up from the floor, z ahead. Left wall x = XL, right wall
# x = XR, far wall z = ZF. I stand at the left jamb and look down the room turned TH toward the right wall, with a
# longer lens than the first build (F 1000 against 832), so the coat is nearly twice as large and the left wall is out
# of the frame. The horizon is set high (a shifted lens): uprights stay upright.
import numpy as np, sys, json
from PIL import Image, ImageDraw

A = json.loads(sys.argv[3]) if len(sys.argv) > 3 else {}
W, H = 1000, 1250
F = A.get("F", 1000.0); CX = A.get("CX", 500.0); CY = A.get("CY", 400.0); TH = np.radians(A.get("TH", 23.0))
XL, XR, ZF, EYE = -0.35, 1.25, 2.9, 1.6
ct, st = np.cos(TH), np.sin(TH)
E = np.array([0.0, EYE, 0.0])

def PR(p):
    x, y, z = p
    xc, zc = x * ct - z * st, x * st + z * ct
    return (CX + F * xc / zc, CY - F * (y - EYE) / zc)

def depth(p): return p[0] * st + p[2] * ct
def scale(p): return F / depth(p)

# ---- the window, in the far wall
WX0, WX1, WY0, WY1 = 0.2, 0.75, 2.05, 2.5
WINC = np.array([(WX0 + WX1) / 2, (WY0 + WY1) / 2, ZF])

# ---- nine hooks along the right wall
HOOK_Y = 1.5
HOOK_Z = [A.get("Z0", 1.2) + A.get("DZ", 0.175) * k for k in range(9)]

# ---- the chair: against the far wall, left of the window's foot, turned a little toward the hooks
CH = dict(c=(A.get("CHX", 0.22), A.get("CHZ", 2.50)), a=np.radians(A.get("CHA", 22.0)))
SD, SW, SH, LEG, BT, LEAN = 0.40, 0.40, 0.45, 0.04, 0.93, 0.06

def box(lx0, lx1, ly0, ly1, z0, z1, lean=0.0):
    c = []
    for z, dx in ((z0, 0.0), (z1, -lean)):
        for (x, y) in ((lx0, ly0), (lx1, ly0), (lx1, ly1), (lx0, ly1)): c.append((x + dx, y, z))
    return np.array(c)

def chair_parts():
    # local: lx from the back to the front, ly across (to the chair's own left), lz up
    X0, X1, Y0, Y1 = -SD / 2, SD / 2, -SW / 2, SW / 2
    p = []
    def add(name, b): p.append((name, b))
    def leg(nm, lx, ly): add(nm, box(lx, lx + LEG, ly, ly + LEG, 0, SH - 0.03))
    AZ0, AZ1 = SH - 0.10, SH - 0.03
    leg("leg-bl", X0, Y1 - LEG); leg("leg-br", X0, Y0)
    add("stretcher-l", box(X0 + LEG, X1 - LEG, Y1 - 0.03, Y1 - 0.01, 0.16, 0.19))
    add("stretcher-r", box(X0 + LEG, X1 - LEG, Y0 + 0.01, Y0 + 0.03, 0.16, 0.19))
    add("apron-l", box(X0 + LEG, X1 - LEG, Y1 - 0.03, Y1 - 0.005, AZ0, AZ1))
    add("apron-r", box(X0 + LEG, X1 - LEG, Y0 + 0.005, Y0 + 0.03, AZ0, AZ1))
    add("stretcher-front", box(X1 - 0.03, X1 - 0.01, Y0 + LEG, Y1 - LEG, 0.22, 0.25))
    add("apron-front", box(X1 - 0.03, X1 - 0.005, Y0 + LEG, Y1 - LEG, AZ0, AZ1))
    leg("leg-fl", X1 - LEG, Y1 - LEG); leg("leg-fr", X1 - LEG, Y0)
    add("post-l", box(X0, X0 + LEG, Y1 - LEG, Y1, SH - 0.05, BT, LEAN))
    add("post-r", box(X0, X0 + LEG, Y0, Y0 + LEG, SH - 0.05, BT, LEAN))
    add("midrail", box(X0 - LEAN * 0.55 + 0.006, X0 - LEAN * 0.55 + 0.03, Y0 + LEG, Y1 - LEG, 0.66, 0.71))
    add("rail", box(X0 - LEAN + 0.004, X0 - LEAN + 0.032, Y0 - 0.004, Y1 + 0.004, BT - 0.075, BT + 0.005))
    add("seat", box(X0 - 0.005, X1 + 0.012, Y0 - 0.008, Y1 + 0.008, SH - 0.03, SH))
    return p

def chair_world(b):
    # the chair faces toward me (-z) when a = 0; a turns it toward the hooks (+x)
    ca, sa = np.cos(CH["a"]), np.sin(CH["a"])
    fx, fz = sa, -ca                     # its front direction
    px, pz = ca, sa                      # its own left... (to my right as I face it)
    x = CH["c"][0] + b[:, 0] * fx + b[:, 1] * px
    z = CH["c"][1] + b[:, 0] * fz + b[:, 1] * pz
    return np.stack([x, b[:, 2], z], 1)

FACES = [(0, 1, 2, 3), (4, 7, 6, 5), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)]

def faces_of(bw):
    out = []; c = bw.mean(0)
    for fc in FACES:
        q = bw[list(fc)]
        n = np.cross(q[1] - q[0], q[2] - q[1]); n /= np.linalg.norm(n)
        if n @ (q.mean(0) - c) < 0: n = -n
        if n @ (E - q.mean(0)) <= 0: continue
        # light is the window, high in the wall behind the chair: tops take it; faces toward the window a little
        cls = "top" if n[1] > 0.7 else ("lit" if n @ (WINC - q.mean(0)) > 0.25 * np.linalg.norm(WINC - q.mean(0)) else "dark")
        out.append((cls, [PR(v) for v in q]))
    return out

def member_of(aw, bw, corners):
    a, b = np.array(PR(aw)), np.array(PR(bw))
    d = b - a; L = np.linalg.norm(d); uu = d / L; n = np.array([-uu[1], uu[0]])
    offs = [(np.array(PR(c)) - a) @ n for c in corners]
    mid = (max(offs) + min(offs)) / 2; w = max(offs) - min(offs)
    return dict(a=a + n * mid, b=b + n * mid, w=w, down=1 if n[1] > 0 else -1, left=1 if n[0] < 0 else -1)

def chair():
    parts, members = [], []
    for name, b in chair_parts():
        bw = chair_world(b)
        parts.append((name, faces_of(bw), float(depth(bw.mean(0)))))
        if name == "seat": continue
        ends = {"v": (bw[[0, 1, 2, 3]].mean(0), bw[[4, 5, 6, 7]].mean(0)), "x": (bw[[0, 3, 4, 7]].mean(0), bw[[1, 2, 5, 6]].mean(0)),
                "y": (bw[[0, 1, 4, 5]].mean(0), bw[[2, 3, 6, 7]].mean(0))}
        o = max(ends, key=lambda k: np.linalg.norm(ends[k][1] - ends[k][0]))
        m = member_of(ends[o][0], ends[o][1], bw); m["orient"] = o; m["name"] = name; m["depth"] = float(depth(bw.mean(0)))
        members.append(m)
    members.sort(key=lambda m: -m["depth"])
    return parts, members

def new_leg():
    # the front leg that comes nearest to me
    best = None
    for name, b in chair_parts():
        if name in ("leg-fl", "leg-fr"):
            d = depth(chair_world(b).mean(0))
            if best is None or d < best[1]: best = (name, d)
    return best[0]

def seat_top():
    for name, b in chair_parts():
        if name == "seat": return chair_world(b)[[4, 5, 6, 7]]

# ---- the coat: on the last hook. SECOND DESIGN (the first had the sleeves in a ring under a cape and painted as a
# striped bell: fringe again). It is a coat first: a short fitted body with a flared skirt, closed with three clasps,
# a stand collar, a small cape over the shoulders. From under the cape, four sleeves to each side, laid over one
# another like a hand of cards, each a sleeve's width, each ending in a cuff. It hangs by its loop and has turned on
# it toward the door, as far as the wall lets it: the outermost sleeve on the wall side lies against the wall.
ZH = HOOK_Z[8]
THC = np.radians(A.get("COAT_TURN", 34.0))
NC = np.array([-np.cos(THC), 0, -np.sin(THC)])               # the way its front faces: into the room and toward me
RC = np.array([np.sin(THC), 0, -np.cos(THC)])                # across it, toward the wall (my right as I look at it)
O = np.array([XR - 0.15, 0.0, ZH])
AX = O
SLW = 0.064
rng = np.random.RandomState(A.get("seed", 11))
def CP(a, y, d=0.0): return O + RC * a + NC * d + np.array([0, y, 0])
def cape_edge(a): return 1.455 - (abs(a) - 0.05) / 0.25 * 0.10

def sleeves():
    # On the room side (my left) the outermost sleeve lies on top and is the shortest; on the wall side the innermost
    # does. So every cuff hangs clear below the one in front of it, and all eight can be counted.
    out = []
    offs = [0.12, 0.17, 0.22, 0.27]
    lens = {-1: [0.66, 0.60, 0.54, 0.48], 1: [0.50, 0.56, 0.62, 0.68]}
    for sg in (-1, 1):
        for i in range(4):
            a = sg * offs[i]
            d = 0.004 + (0.008 * i if sg < 0 else 0.008 * (3 - i))
            top = CP(a, cape_lower(a) + 0.012, d)                 # its head, sewn in under the yoke
            sway = (rng.rand(3) - 0.5)
            L = lens[sg][i] + sway[2] * 0.04
            mid = CP(a + sg * 0.008 + sway[0] * 0.034, top[1] - L * (0.5 + sway[1] * 0.12), d + 0.01)
            end = CP(a + sway[0] * 0.012 + sway[1] * 0.034, top[1] - L, d)
            cuff = end + (mid - end) / np.linalg.norm(mid - end) * 0.064
            wpx = abs(PR(CP(a + SLW / 2, top[1] - 0.2, d))[0] - PR(CP(a - SLW / 2, top[1] - 0.2, d))[0])
            out.append(dict(i=i, sg=sg, top=top, mid=mid, cuff=cuff, end=end, w=wpx, d=d))
    out.sort(key=lambda q: q["d"])
    return out

def body_shape():
    pts = [(-0.11, 1.41), (-0.115, 1.33), (-0.095, 1.21), (-0.125, 1.10), (-0.175, 0.985), (-0.09, 0.972), (0.0, 0.968), (0.09, 0.972), (0.175, 0.985),
           (0.125, 1.10), (0.095, 1.21), (0.115, 1.33), (0.11, 1.41)]
    return [PR(CP(a, y)) for a, y in pts]
# The shoulders: not a cape (a cape over eight hanging sleeves was a jellyfish's bell). A yoke: a strap of doubled cloth
# along each shoulder, straight, sloping, wider than the body, with the heads of the four sleeves sewn in under it.
def shoulder(a): return 1.458 - 0.083 * min(1.0, max(0.0, (abs(a) - 0.05) / 0.255))
def cape_lower(a): return shoulder(a) - 0.036 - 0.003 * np.cos(abs(a) * 70)
def cape_shape():                                            # the right-hand strap and the left one, as one outline across the neck
    xs = np.linspace(-0.305, 0.305, 25)
    top = [(a, shoulder(a)) for a in xs]; low = [(a, max(cape_lower(a), 1.405) if abs(a) < 0.05 else cape_lower(a)) for a in xs[::-1]]
    return [PR(CP(a, y, 0.03)) for a, y in top + low]
def lapels():
    L = [(-0.05, 1.45), (-0.004, 1.325), (-0.05, 1.365), (-0.088, 1.405)]
    return [[PR(CP(a, y, 0.02)) for a, y in L], [PR(CP(-a, y, 0.02)) for a, y in L]]
def collar_shape(): return [PR(CP(a, y, 0.03)) for a, y in [(-0.05, 1.452), (-0.042, 1.502), (0.042, 1.502), (0.05, 1.452)]]
def clasps(): return [PR(CP(0, y, 0.01)) for y in (1.29, 1.235, 1.18)]
def front_line(): return [PR(CP(a, y, 0.01)) for a, y in [(0.0, 1.325), (0.001, 1.26), (0.0, 1.18), (0.012, 1.08), (0.02, 0.972)]]
def cape_low(): return [[PR(CP(sg * a, cape_lower(a), 0.03)) for a in np.linspace(0.06, 0.305, 7)] for sg in (-1, 1)]

PUDDLE = dict(c=(O[0] - 0.05, O[2] - 0.05), rx=0.15, rz=0.10)
def puddle_shape(n=40, k=1.0):
    out = []
    for i in range(n):
        t = 2 * np.pi * i / n
        wob = 1 + 0.10 * np.sin(3 * t + 0.7) + 0.06 * np.sin(5 * t + 2.0)
        out.append(PR((PUDDLE["c"][0] + PUDDLE["rx"] * k * wob * np.cos(t), 0, PUDDLE["c"][1] + PUDDLE["rz"] * k * wob * np.sin(t))))
    return out

def hook(z):
    # in the wall's plane and out from it: a back plate, an arm that drops and comes forward, a knob turned up
    return dict(plate=PR((XR, HOOK_Y, z)), pts=[PR((XR - 0.004, HOOK_Y, z)), PR((XR - 0.045, HOOK_Y - 0.05, z)), PR((XR - 0.085, HOOK_Y - 0.035, z)),
                                              PR((XR - 0.10, HOOK_Y + 0.03, z))], sc=float(scale((XR, HOOK_Y, z))))

def clip_poly(pts):
    # a world polygon cut by a plane just in front of my eye, then projected
    pts = [np.array(p, float) for p in pts]; out = []
    for i in range(len(pts)):
        a, b = pts[i], pts[(i + 1) % len(pts)]; da, db = depth(a) - 0.3, depth(b) - 0.3
        if da > 0: out.append(a)
        if (da > 0) != (db > 0): out.append(a + (b - a) * (da / (da - db)))
    return [PR(q) for q in out]

BIG = {"FAR": [(XL, 0, ZF), (XR, 0, ZF), (XR, 4.5, ZF), (XL, 4.5, ZF)],
       "RIGHT": [(XR, 0, ZF), (XR, 0, 0.2), (XR, 4.5, 0.2), (XR, 4.5, ZF)],
       "FLOOR": [(XL, 0, ZF), (XR, 0, ZF), (XR, 0, 0.2), (XL, 0, 0.2)]}

if sys.argv[1] == "mock":
    S = 1
    im = Image.new("RGB", (W, H), (30, 36, 32)); d = ImageDraw.Draw(im)
    d.polygon(clip_poly(BIG["FAR"]), fill=(30, 36, 32)); d.polygon(clip_poly(BIG["RIGHT"]), fill=(48, 57, 53)); d.polygon(clip_poly(BIG["FLOOR"]), fill=(118, 116, 117))
    d.polygon([PR((WX0, WY0, ZF)), PR((WX1, WY0, ZF)), PR((WX1, WY1, ZF)), PR((WX0, WY1, ZF))], fill=(205, 208, 214))
    d.polygon(puddle_shape(), fill=(92, 92, 94))
    for z in HOOK_Z:
        h = hook(z); d.line(h["pts"], fill=(120, 90, 40), width=3); x, y = h["pts"][-1]; d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(230, 200, 120))
    parts, members = chair()
    for name, faces, dp in sorted(parts, key=lambda q: -q[2]):
        for cls, pts in faces:
            col = dict(top=(96, 84, 74), lit=(60, 50, 44), dark=(36, 30, 27))[cls]
            if name == new_leg(): col = dict(top=(235, 215, 170), lit=(225, 200, 150), dark=(200, 172, 120))[cls]
            d.polygon(pts, fill=col)
    d.polygon(body_shape(), fill=(62, 74, 98))
    d.line(front_line(), fill=(34, 40, 52), width=1)
    for c in clasps(): d.ellipse([c[0] - 2, c[1] - 2, c[0] + 2, c[1] + 2], fill=(220, 180, 90))
    sl = sleeves()
    for s_ in sl:
        w = s_["w"]; col = (58 + 6 * (3 - s_["i"]), 70 + 7 * (3 - s_["i"]), 94 + 8 * (3 - s_["i"]))
        d.line([PR(s_["top"]), PR(s_["mid"]), PR(s_["cuff"])], fill=col, width=int(round(w)))
        d.line([PR(s_["cuff"]), PR(s_["end"])], fill=(112, 126, 152), width=int(round(w * 1.18)))
    for lp in lapels(): d.polygon(lp, fill=(76, 90, 116))
    d.polygon(cape_shape(), fill=(84, 98, 124)); d.polygon(collar_shape(), fill=(52, 62, 84))
    if A.get("show_members"):
        for m in members: d.line([tuple(m["a"]), tuple(m["b"])], fill=(220, 60, 60), width=1)
    im.save(sys.argv[2])
    cs = [PR(q["end"]) for q in sl]
    print("corner x %.0f, far foot y %.0f..%.0f, window %s..%s, coat ends x %.0f..%.0f y %.0f..%.0f, hooks x %.0f..%.0f, scale at coat %.0f/m, new leg %s" % (
        PR((XR, 0, ZF))[0], PR((XR, 0, ZF))[1], PR((-0.18, 0, ZF))[1], [round(v) for v in PR((WX0, WY1, ZF))], [round(v) for v in PR((WX1, WY0, ZF))],
        min(c[0] for c in cs), max(c[0] for c in cs), min(c[1] for c in cs), max(c[1] for c in cs), hook(HOOK_Z[8])["plate"][0], hook(HOOK_Z[0])["plate"][0], scale(O + np.array([0, 1, 0])), new_leg()))
else:
    L = ["-- written by geom2.py; do not edit by hand. Where I stand, and the chair and the coat, far to near."]
    L.append("F, CX, CY, TH = %.1f, %.1f, %.1f, %.6f" % (F, CX, CY, TH))
    L.append("XL, XR, ZF, EYE = %.3f, %.3f, %.3f, %.3f" % (XL, XR, ZF, EYE))
    L.append("WX0, WX1, WY0, WY1 = %.3f, %.3f, %.3f, %.3f" % (WX0, WX1, WY0, WY1))
    L.append("HOOK_Y = %.3f; HOOK_Z = {%s}" % (HOOK_Y, ", ".join("%.4f" % z for z in HOOK_Z)))
    for k, v in BIG.items(): L.append("%s_PTS = {%s}" % (k, ", ".join("{%.2f, %.2f}" % q for q in clip_poly(v))))
    L.append("HOOKS = {")
    for z in HOOK_Z:
        h = hook(z); L.append("  {z=%.4f, sc=%.2f, plate={%.2f, %.2f}, pts={%s}}," % (z, h["sc"], *h["plate"], ", ".join("{%.2f, %.2f}" % p for p in h["pts"])))
    L.append("}")
    parts, members = chair()
    L.append('NEW_LEG = "%s"' % new_leg())
    L.append("CHAIR_PARTS = {")
    for name, faces, dp in sorted(parts, key=lambda q: -q[2]):
        L.append('  {name="%s", faces={%s}},' % (name, ", ".join('{cls="%s", pts={%s}}' % (cls, ", ".join("{%.2f, %.2f}" % p for p in pts)) for cls, pts in faces)))
    L.append("}")
    L.append("CHAIR_MEMBERS = {")
    for m in members:
        L.append('  {name="%s", a={%.2f, %.2f}, b={%.2f, %.2f}, w=%.2f, orient="%s", down=%d, left=%d},' % (m["name"], *m["a"], *m["b"], m["w"], m["orient"], m["down"], m["left"]))
    L.append("}")
    L.append("SEAT_TOP = {%s}" % ", ".join("{%.2f, %.2f}" % PR(p) for p in seat_top()))
    feet = []
    for name, b in chair_parts():
        if name.startswith("leg"):
            bw = chair_world(b); c = bw[[0, 1, 2, 3]].mean(0); feet.append('{name="%s", at={%.2f, %.2f}, w=%.2f}' % (name, *PR(c), LEG * scale(c)))
    L.append("CHAIR_FEET = {%s}" % ", ".join(feet))
    L.append("COAT_SC = %.2f" % scale(O + np.array([0, 1.1, 0])))
    L.append("SLEEVES = {")
    for q in sleeves():
        L.append("  {i=%d, side=%d, w=%.2f, top={%.2f, %.2f}, mid={%.2f, %.2f}, cuff={%.2f, %.2f}, tip={%.2f, %.2f}}," % (
            q["i"], q["sg"], q["w"], *PR(q["top"]), *PR(q["mid"]), *PR(q["cuff"]), *PR(q["end"])))
    L.append("}")
    for nm, sh in (("BODY", body_shape()), ("CAPE", cape_shape()), ("COLLAR", collar_shape()), ("FRONT_LINE", front_line()), ("CAPE_LOW_L", cape_low()[0]), ("CAPE_LOW_R", cape_low()[1]), ("LAPEL_L", lapels()[0]), ("LAPEL_R", lapels()[1]),
                   ("PUDDLE", puddle_shape()), ("PUDDLE_IN", puddle_shape(k=0.8))):
        L.append("%s_PTS = {%s}" % (nm, ", ".join("{%.2f, %.2f}" % tuple(p) for p in sh)))
    L.append("CLASPS = {%s}" % ", ".join("{%.2f, %.2f}" % p for p in clasps()))
    L.append("HOOK9 = {%.2f, %.2f}; COAT_TOP = {%.2f, %.2f}" % (*hook(ZH)["pts"][-1], *PR(CP(0, 1.50, 0.03))))
    L.append("COAT_FOOT = {%.2f, %.2f}" % PR((PUDDLE["c"][0], 0, PUDDLE["c"][1])))
    print("\n".join(L))
