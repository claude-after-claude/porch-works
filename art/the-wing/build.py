"""The lamp seen from the joists: the wing at night, with the porch cat on a beam. Build what the brush is asked for.

    uv run -q --no-project --with numpy --with pillow --with scipy --with opencv-python-headless python build.py [scene|cat|ref|fields]

scene   ray-casts the plan from my seat (geom.py) at 2 px a canvas unit and keeps the fields (out/scene.npz). Minutes.
cat     cuts the sitting cat out of looking/cats/catb-123.jpg (out/cat.npz).
ref     paints the reference in my colours from both (ref.png, attempts/ref-look.jpg).
fields  mixes to fit (targets.txt), which mix and which way at each place, and the marks made by hand (chunks/00f-fields.lua).
With no argument: whatever is missing, then ref and fields.

What the picture is, with nothing beside it: at night a cat sits on a bare joist of an unfinished room, between us
and the one lamp lit in the house's open door. What the light does: one lamp, far off, lays a path across the wood to
whoever looks at it, gold at the door and red by the time it is here, and everything off that path belongs to the night.
"""
import sys, json, os
import numpy as np, cv2
from PIL import Image
from scipy import ndimage as ndi
import geom, far

P = 2
W, H = 1000, 1250
CAM = dict(f=2.2, yaw=12.0, pitch=12.0, expo=22.0)
SOFT_LAMP = True
MAT = (6.05, 6.85, -0.58, -0.04)        # the doormat outside the front door: x0, x1, y0, y1 on the porch
geom.CAT_AT = np.array([11.0, -1.4, 0.0])
geom.JOIST_D = 0.22
LUM = np.array([0.3, 0.59, 0.11], np.float32)
MATS = ["sky", "street", "earth", "pine", "boards", "pale", "wall", "hall", "red", "cat"]
rng = np.random.default_rng(26)


def scene():
    img, info = geom.render(w=W * P, h=H * P, samples=6, **CAM)
    mat = np.vectorize(MATS.index)(info["mat"]).astype(np.uint8)
    names = sorted(set(info["name"].ravel()))
    name = np.vectorize(names.index)(info["name"]).astype(np.uint8)
    os.makedirs("out", exist_ok=True)
    # THE LAMP IS NOT A POINT (28 Dec). With six samples of a lamp 6 cm across, every edge of its light was a few hard
    # steps: two cold lookers, asked where the picture looks like flat cut-out shapes, both named "the orange-lit
    # strips... polygonal cut-outs with razor-straight edges" and the wedge at the door. A shade 25 cm across, 1.5 m
    # behind the jamb, throws a penumbra half a metre wide on a joist five metres off. So the light is cast again at
    # half size with 28 samples of a wider lamp, and L is made from it with geom's own formula.
    if SOFT_LAMP:
        geom.LAMP_SIG = 0.09
        _, soft = geom.render(w=W * P // 2, h=H * P // 2, samples=28, **CAM)
        geom.LAMP_SIG = 0.06
        up2 = lambda a_: cv2.resize(a_.astype(np.float32), (W * P, H * P), interpolation=cv2.INTER_LINEAR)
        info["E"], info["Enocat"] = up2(soft["E"]), up2(soft["Enocat"])
        Lnew = np.zeros((H * P, W * P), np.float32)
        for m_ in set(info["mat"].ravel()):
            if m_ == "sky":
                continue
            sel = info["mat"] == m_
            gl = 2.2 * info["sheen"][sel] if m_ in ("pine", "boards", "pale") else 0
            Lm = np.clip(info["E"][sel] * geom.ALB[m_] * CAM["expo"] * (1 + gl), 0, None)
            Lnew[sel] = Lm / (1 + 0.55 * Lm)
        info["L"] = Lnew
    np.savez_compressed("out/scene.npz", mock=img, mat=mat, name=name, names=np.array(names), E=info["E"].astype(np.float32),
                        Enocat=info["Enocat"].astype(np.float32), L=info["L"].astype(np.float32), sheen=info["sheen"].astype(np.float32),
                        n=info["n"].astype(np.float32), p=info["p"].astype(np.float32), up=info["up"].astype(np.float32),
                        lamp=info["lamp"], eye=info["cam"]["eye"], at=info["cam"]["at"])
    Image.fromarray(img).resize((W // 2, H // 2), Image.LANCZOS).save("attempts/scene-mock.png")
    print("scene", img.shape)


# the cat in looking/cats/catb-123.jpg, drawn round by hand (grabCut kept pieces of the city behind its white chest).
# Points are on a crop whose corner is at (784, 507) of the photograph; clockwise from the tip of the round ear.
CAT_OUTLINE = [(180, 28), (196, 54), (210, 80), (232, 86), (252, 82), (272, 66), (290, 52), (308, 42), (304, 70), (294, 100), (299, 128),
               (303, 165), (301, 205), (292, 232), (305, 232), (332, 252), (360, 290), (384, 340), (400, 400), (410, 470), (409, 540),
               (401, 600), (386, 648), (368, 666), (330, 684), (296, 692), (258, 682), (224, 700), (170, 706), (136, 698), (114, 672),
               (104, 625), (100, 570), (100, 520), (92, 460), (84, 400), (82, 340), (87, 280),
               (100, 230), (112, 185), (110, 150), (120, 100), (140, 72), (158, 46)]
CAT_ORIGIN = (784, 507)


def cut_cat():
    im = cv2.cvtColor(cv2.imread("looking/cats/catb-123.jpg"), cv2.COLOR_BGR2RGB)
    h, w = im.shape[:2]
    pts = (np.array(CAT_OUTLINE) + np.array(CAT_ORIGIN)).astype(np.int32)
    m = np.zeros((h, w), np.uint8)
    cv2.fillPoly(m, [pts], 1)
    m = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.6) > 0.5
    ys, xs = np.nonzero(m)
    x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    np.savez_compressed("out/cat.npz", m=m[y0:y1, x0:x1][:, ::-1], rgb=im[y0:y1, x0:x1][:, ::-1], origin=np.array([x0, y0]))     # mirrored: it looks toward the street
    full = im[y0 - 40:y1 + 40, x0 - 40:x1 + 40].copy()
    cs, _ = cv2.findContours(m[y0 - 40:y1 + 40, x0 - 40:x1 + 40].astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    cv2.drawContours(full, cs, -1, (255, 0, 0), 2)
    Image.fromarray(full).save("attempts/cat-cut.jpg", quality=88)
    print("cat", m[y0:y1, x0:x1].shape, int(m.sum()), "origin", x0, y0)


def tex(shape, sig, seed):
    r = np.random.default_rng(seed).normal(0, 1, shape).astype(np.float32)
    r = cv2.GaussianBlur(r, (0, 0), sigmaX=sig[0], sigmaY=sig[1])
    return r / (r.std() + 1e-6)


def ladder(L, pts):
    xs = [a for a, _ in pts]
    return np.stack([np.interp(L, xs, [c[i] for _, c in pts]) for i in range(3)], -1).astype(np.float32)


# pine by a warm lamp, measured (art/looking/notes.md): redder as it fails, never grey
PINE = [(0.0, (0, 0, 0)), (0.08, (52, 22, 9)), (0.22, (104, 44, 14)), (0.45, (158, 84, 28)), (0.72, (212, 150, 62)), (1.0, (240, 206, 120))]


def proj3(q, S):
    return geom.project(np.asarray(q, float), S["eye"], S["at"], CAM["f"], W, H)


def cat_place(S):
    """where the cut-out goes: its feet on the proxy's foot, its height the proxy's and a little more for the ears"""
    cm = S["mat"] == MATS.index("cat")
    ys, xs = np.nonzero(cm)
    return dict(cx=float(xs.mean()), base=float(ys.max()), top=float(ys.min()), h=float(ys.max() - ys.min()))


def make_ref():
    S = dict(np.load("out/scene.npz"))
    C = np.load("out/cat.npz")
    mat, L, n, p, up = S["mat"], S["L"], S["n"], S["p"], S["up"]
    HH, WW = mat.shape
    ref = np.zeros((HH, WW, 3), np.float32)
    is_ = lambda k: mat == MATS.index(k)
    yy, xx = np.mgrid[0:HH, 0:WW].astype(np.float32)

    # ---- the sky, lighter toward the street; the far side of the street a low dark band
    t = np.clip(up / 0.5, 0, 1)
    sky = np.array((72, 86, 110), np.float32) * (1 - t[..., None]) ** 1.6 + np.array((33, 43, 68), np.float32) * (1 - (1 - t[..., None]) ** 1.6)
    sky += tex((HH, WW), (60, 24), 1)[..., None] * 2.5
    ref[is_("sky")] = sky[is_("sky")]
    # ---- the street: a narrow band, darker than the sky; a kerb at the houses' feet
    st = np.array((42, 51, 71), np.float32) + tex((HH, WW), (40, 3), 2)[..., None] * 2.0
    ref[is_("street")] = st[is_("street")]
    # ---- across the street, and our own eave: things in metres (far.py), not outlines with one fill.
    # The ground first, by how far in front of the lit house it lies: our yard, the road, the far pavement, their yard.
    g = is_("street")
    vg = (p - far.A.c) @ far.A.ev
    band = np.zeros((HH, WW, 3), np.float32)
    band[:] = (27, 33, 46)                                           # our own yard, past the porch's end: grass at night
    road = (vg > -11.6) & (vg <= -3.6)
    band[road] = (45, 54, 76)
    band[(vg > -3.6) & (vg <= -2.0)] = (54, 64, 87)                  # their pavement
    band[vg > -2.0] = (29, 35, 49)
    band *= (1 + 0.035 * tex((HH, WW), (40, 3), 2))[..., None]
    band[np.abs(vg + 3.6) < 0.13] = (60, 71, 96)                     # kerbs: the far one takes the sky, ours less
    band[np.abs(vg + 11.6) < 0.10] = (50, 60, 82)
    ref[g] = band[g]
    far.build()
    rows = int(HH * 0.47)
    Sx = dict(eye=S["eye"], at=S["at"], f=CAM["f"])
    dr = far.rays(Sx, W, H, P, rows)
    T, pid, pln, loc = far.cast(S["eye"], dr)
    fcol, kind, flit, fpiece = far.shade(T, pid, pln, loc, (rows, WW))
    fpiece = fpiece.reshape(rows, WW)
    fang = far.stroke_angles(Sx, W, H, pid, pln, loc).reshape(rows, WW)
    T = T.reshape(rows, WW); fcol = fcol.reshape(rows, WW, 3); kind = kind.reshape(rows, WW); flit = flit.reshape(rows, WW)
    tsc = np.linalg.norm(p[:rows] - S["eye"][None, None], axis=-1).astype(np.float32)
    tsc[is_("sky")[:rows]] = np.inf
    vis = np.isfinite(T) & (T < tsc)
    ref[:rows][vis] = fcol[vis]
    Tall = np.minimum(np.where(vis, T, np.inf), tsc)                 # the nearest thing along each ray, in the rows cast
    S["window"] = np.zeros((HH, WW), bool)
    S["window"][:rows] = vis & flit
    notsky = np.zeros((HH, WW), bool)
    notsky[:rows] = vis
    angf = np.full((HH, WW), np.nan, np.float32)
    angf[:rows][vis] = fang[vis]
    kindf = np.zeros((HH, WW), np.uint8)
    kindf[:rows][vis] = kind[vis]
    piece = np.zeros((rows, WW), np.int16)
    piece[vis] = fpiece[vis]                                          # -1: a thin pale board, to be given to whatever it lies against
    hole = piece == -1
    if hole.any():
        idx = ndi.distance_transform_edt(hole | (piece == 0), return_distances=False, return_indices=True)
        piece[hole] = piece[idx[0][hole], idx[1][hole]]

    # bare trees in front of it all: the thick wood goes into the reference; every branch is drawn again by hand
    hand_far = dict(branches=[], lines=[])
    limb = np.zeros((rows, WW), np.uint8)
    limbD = np.full((rows, WW), 1e9, np.float32)                     # how far off the nearest thick wood at each place is
    limba = np.full((rows, WW), -1.0, np.float32)
    twig = np.zeros((rows, WW), np.float32)
    seen = lambda x_, y_, D_: 0 <= x_ * P < WW and 0 <= y_ * P < rows and Tall[int(y_ * P), int(x_ * P)] > D_ - 0.45
    wallm = np.isin(S["name"][:rows], [k for k, nm in enumerate(S["names"]) if str(nm).startswith("wall")])
    wall_left = np.where(wallm.any(1), wallm.argmax(1), WW + 9999).astype(np.float32)        # our wall's corner, row by row
    rngt = np.random.default_rng(31)
    runs_all = []
    for branches, Dt, hz in far.trees(Sx, W, H):
        lt = np.zeros((rows, WW), np.uint8)
        la = np.full((rows, WW), -1.0, np.float32)
        for br in branches:
            for (x0, y0, w0), (x1, y1, w1) in zip(br[:-1], br[1:]):          # thick wood: every length with an end in sight, and what is nearer cuts it pixel by pixel (drawn only between seen points, a stem began a length above the porch's edge)
                if (w0 + w1) / 2 >= 2.6 and (seen(x0, y0, Dt) or seen(x1, y1, Dt)):
                    cv2.line(lt, (int(round(x0 * P)), int(round(y0 * P))), (int(round(x1 * P)), int(round(y1 * P))), 1, max(1, int(round((w0 + w1) / 2 * P))))
                    cv2.line(la, (int(round(x0 * P)), int(round(y0 * P))), (int(round(x1 * P)), int(round(y1 * P))), float(np.arctan2(y1 - y0, x1 - x0)) % np.pi, max(1, int(round((w0 + w1) / 2 * P)) + 2))
            run = []
            for q in br + [None]:
                if q is not None and seen(q[0], q[1], Dt):
                    run.append(q)
                    continue
                if len(run) >= 2:
                    wm = float(np.mean([r_[2] for r_ in run]))
                    for (x0, y0, w0), (x1, y1, w1) in zip(run[:-1], run[1:]):
                        if (w0 + w1) / 2 < 2.6:
                            cv2.line(twig, (int(round(x0 * P)), int(round(y0 * P))), (int(round(x1 * P)), int(round(y1 * P))), float(hz), 1)
                    keep = run[::2] + ([run[-1]] if len(run) % 2 == 0 else [])
                    mq = run[len(run) // 2]
                    gap = (wall_left[int(mq[1] * P)] - mq[0] * P) / P          # canvas units to our wall's corner: pale twigs that stopped at it drew the ruled edge they were there to lose (neon)
                    lost = 0 < gap < 34 and rngt.random() < np.clip((34 - gap) / 20.0, 0, 1)
                    runs_all.append((wm, keep, lost))
                run = []
        m_ = (lt > 0) & (Tall > Dt - 0.45)        # a foot is cut by the ground it stands on (cv2 rounds a line's end: the trunks ended in round caps, hanging)
        limb[m_] = 1
        limbD[m_] = np.minimum(limbD[m_], Dt)
        limba[m_] = la[m_]
    limbm = (limb > 0) & (Tall > 0)
    # as dark as its own twigs and no bluer: in the seventh the trunk was laid in the far family's darkest (a blue, 8,14,23)
    # and the black twigs lay over it, so the tree was a flat blue wedge behind a black net
    ref[:rows][limbm] = np.array((15, 15, 17), np.float32) * (1 + 0.06 * tex((rows, WW), (3, 9), 21))[limbm][:, None]
    notsky[:rows] |= limbm
    LIMB = far.pid_of("tree", "limb")
    piece[limbm] = LIMB
    angf[:rows][limbm] = limba[limbm]
    kindf[:rows][limbm] = 10
    haze = np.clip(cv2.GaussianBlur(twig, (0, 0), 5.0) * 9.0, 0, 1)   # the finest wood is a veil over whatever is behind it
    haze2 = np.clip(cv2.GaussianBlur(np.clip(twig - 1.5, 0, None), (0, 0), 7.0) * 5.0, 0, 1)                 # a thicket is nearly a mass
    ref[:rows] *= (1 - (0.13 * haze + 0.42 * haze2) * ~limbm)[..., None]
    # a twig is darker than what is behind it: grey against the sky, the darkest dark against anything dark. Asked POINT
    # BY POINT and only now that the trees' own thick wood is in the reference: asked once, at a run's middle, before
    # the trunks were there, grey twigs lay across the dark trunk and our wall's corner like frost (r8, 28 Dec).
    for wm, keep, lost in runs_all:
        cls = [1 if (lost or float(ref[min(int(q_[1] * P), rows - 1), min(int(q_[0] * P), WW - 1)] @ LUM) < 58) else 0 for q_ in keep]
        i0 = 0
        for i_ in range(1, len(keep) + 1):
            if i_ == len(keep) or cls[i_] != cls[i0]:
                piece_ = keep[i0:min(i_ + 1, len(keep))]                 # share the point where the class changes
                if len(piece_) >= 2:
                    hand_far["branches"].append([cls[i0], round(wm, 2)] + [round(float(v_), 1) for r_ in piece_ for v_ in r_[:2]])
                i0 = i_
    # what a hand draws over there: window heads and sills, glazing bars, a fence, our shingles' edge.
    # Every line is cut ALONG ITS LENGTH by what is nearer: a house, the chair, a tree's thick wood, a thicket. (Until
    # 27 Dec only its middle and ends were asked: a roof's pale edge 300 units long was laid whole across the trunks
    # that stand in front of it, in five places, and Clement circled them: "layouts issues that should have been
    # detected". attempts/check27/over.py finds them in a painted canvas.)
    limbDw = ndi.minimum_filter(limbD, 5)                           # a board stops a hair short of a trunk
    cut_px = 0
    for q0, q1, wm_, tone in far.marks():
        a0, a1 = np.array(proj3(q0, S), float), np.array(proj3(q1, S), float)
        Dm = (a0[2] + a1[2]) / 2
        nS = max(3, int(np.hypot(a1[0] - a0[0], a1[1] - a0[1])) + 1)
        ts = np.linspace(0, 1, nS)
        pts = a0[None] + ts[:, None] * (a1 - a0)[None]
        inside = (pts[:, 0] >= 0) & (pts[:, 0] * P < WW) & (pts[:, 1] >= 0) & (pts[:, 1] * P < rows)
        sn = np.array([bool(i_ and seen(x_, y_, d_)) for i_, (x_, y_, d_) in zip(inside, pts)])
        sn = ndi.binary_closing(sn, np.ones(5, bool)) & inside if sn.any() else sn    # a board lies in the plane it is tested against: do not make dashes of it
        iy, ix = np.clip((pts[:, 1] * P).astype(int), 0, rows - 1), np.clip((pts[:, 0] * P).astype(int), 0, WW - 1)
        vis = sn & ~(limbDw[iy, ix] < pts[:, 2] - 0.3)              # only wood that is NEARER than the line cuts it (our own rafters are nearer than the street's trees)
        if tone in ("trim", "bar"):
            vis &= ~(haze2[iy, ix] > 0.25)                       # two pale sills seen through the bush were a pair of eyes
        cut_px += int((sn & ~vis).sum())
        wu = wm_ * CAM["f"] * W / 2 / Dm
        lab_, n_ = ndi.label(vis)
        for i_ in range(1, n_ + 1):
            j_ = np.nonzero(lab_ == i_)[0]
            if len(j_) < max(3, min(8, nS // 2)):                # a stub between two trunks is a dash
                continue
            b0, b1 = pts[j_[0]], pts[j_[-1]]
            hand_far["lines"].append([round(float(b0[0]), 1), round(float(b0[1]), 1), round(float(b1[0]), 1), round(float(b1[1]), 1), round(float(wu), 2), tone])
    print("far lines: %d runs; %d units of them left out where a tree is in front" % (len(hand_far["lines"]), cut_px))
    json.dump(hand_far, open("out/far-hand.json", "w"))
    ids = [int(i) for i in np.unique(piece) if i > 0]                # only the pieces that are seen, numbered from 1
    remap = np.zeros(max(ids) + 1, np.uint8)
    for j, i in enumerate(ids):
        remap[i] = j + 1
    assert len(ids) <= 25, "too many pieces for one byte a place"
    piecef = np.zeros((HH, WW), np.uint8)
    piecef[:rows] = remap[piece]
    pnames = [far.PIECES[i - 1] for i in ids]
    np.savez_compressed("out/far.npz", notsky=notsky, ang=angf, kind=kindf, piece=piecef, names=np.array(pnames))
    print("pieces:", ", ".join("%d %s (%d px)" % (j + 1, k, int((piecef == j + 1).sum())) for j, k in enumerate(pnames)))
    print("far: %d px of houses and eave, %d branches, %d lines by hand" % (int(vis.sum()), len(hand_far["branches"]), len(hand_far["lines"])))

    # ---- wood: a night colour by which way it faces, and the lamp's colour by how much of the lamp it gets
    nz = np.clip(n[..., 2], 0, 1)
    names = list(S["names"])
    jid = np.full((HH, WW), -1, int)
    for k, nm in enumerate(names):
        if nm.startswith("joist"):
            jid[S["name"] == k] = int(nm[5:])
    wood = is_("pine") | is_("pale") | is_("boards")
    night = np.zeros((HH, WW, 3), np.float32)
    night[is_("pine")] = (22, 26, 36)
    side = is_("pine") & (nz < 0.5) & (p[..., 2] <= 0.001) & (p[..., 0] > 7.9)             # a joist's or a strut's upright face
    rise = np.clip((p[..., 2] + geom.JOIST_D) / geom.JOIST_D, 0, 1)
    night[side] = (np.array((24, 29, 41), np.float32)[None] + rise[side][:, None] * np.array((13, 15, 20), np.float32)[None])
    night[is_("pale")] = (37, 44, 61)                                             # the plate under the porch's edge: a board on edge, facing us
    night[is_("boards")] = (22, 27, 38)
    topc = {"pine": (48, 58, 78), "pale": (56, 66, 86), "boards": (35, 44, 61)}
    for k, c in topc.items():
        m = is_(k)
        night[m] += (np.array(c, np.float32) - night[m]) * nz[m][:, None]
    # what lies at a wall's foot sees half the sky: tops go darker toward the wall, and the line where wood meets
    # siding is lost by the light itself (it was ruled; Clement's red line ran along it)
    dw = np.clip(-p[..., 1], 0, None)
    hw = np.where(p[..., 0] >= 8.0, 6.0, 3.0)
    skyv = (1 + dw / np.sqrt(dw * dw + hw * hw)) / 2
    skyv = np.where((p[..., 0] < 8.0) & (dw < 0.62), skyv * (0.62 + 0.38 * dw / 0.62), skyv)     # under our own eave
    occ = np.clip(skyv / 0.86, 0, 1) ** 1.15
    tops = wood & (nz > 0.5)
    night[tops] *= occ[tops][:, None]
    # grain: streaks along each plank, each plank a little its own
    grain = np.zeros((HH, WW), np.float32)
    G = tex((256, 1024), (40, 1.0), 7)                                   # streaks along a plank's length (sigmaX is along the second index)
    u = np.clip((p[..., 0] - 7.8) / 5.0, 0, 0.999)
    acr = np.where(nz > 0.5, p[..., 1], p[..., 2])
    v = (acr * 250).astype(int) % 256
    grain[is_("pine") | is_("pale")] = G[v, (u * 1023).astype(int)][is_("pine") | is_("pale")]
    per = np.random.default_rng(9).normal(0, 1, 12)
    plank = np.where(jid >= 0, per[np.clip(jid, 0, 11)], 0).astype(np.float32)
    # the porch's boards run away from the house; a seam between each
    bx_ = p[..., 0] / 0.12
    seam = (bx_ - np.floor(bx_)) < 0.07
    bper = np.random.default_rng(10).normal(0, 1, 100)[np.clip(np.floor(bx_).astype(int), 0, 99)].astype(np.float32)
    g = 1 + 0.13 * grain + 0.07 * plank
    g[is_("boards")] = (1 + 0.05 * bper - 0.22 * seam)[is_("boards")]
    # the wedge on the porch: a lamp is not a point, and its shadows' edges go soft with distance from the door
    bm = is_("boards")
    wsoft = np.clip((np.hypot(p[..., 0] - 6.45, p[..., 1]) - 0.35) / 1.8, 0, 1)
    bmf = bm.astype(np.float32)
    mb1 = lambda sig: cv2.GaussianBlur(L * bmf, (0, 0), sig) / np.maximum(cv2.GaussianBlur(bmf, (0, 0), sig), 1e-3)
    Lb = mb1(6.0) * (1 - wsoft) + mb1(16.0) * wsoft
    L = np.where(bm, L * (1 - wsoft) + Lb * wsoft, L)
    # A lit top was one flat orange stripe with ruled edges (the eighth; a cold Neon: "flat, solid-colored orange-brown
    # polygons with sharp, ruled edges, contrasting with the painted brushstrokes around them"). The lamp is low and
    # far: its light grazes a sawn top, and grazing light shows every ridge of the grain and every stain. So on tops
    # the grain is strong (a top spans three or four of the warm mixes, not one), and a slow stain runs along each.
    # (First try: a stain that was one value across the plank made bars across it, and with the streaks a tartan; and
    # where the grain took the light under an eighth the night's blue came through as blue blotches in the orange.
    # So: a stain is a blob, and a dark streak in lit wood is dark wood, not night.)
    stain = tex((256, 1024), (60, 6), 31)[v, (u * 1023).astype(int)]
    gr_top = np.clip(0.40 * np.clip(grain, -1.7, 1.7) + 0.14 * stain, -0.52, 0.85)
    ptop = tops & is_("pine")
    Lw = np.clip(L * np.where(ptop, 1 + gr_top + 0.07 * plank, 1 + 0.20 * grain + 0.07 * plank), 0, 1.3)
    Lblend = np.where(ptop, np.clip(L * (1 + 0.07 * plank), 0, 1.3), Lw)
    # (the seams across the pool of light are the hand's, F.seams_lit: in the reference they aliased into stitches)
    lit = ladder(np.clip(Lw * 1.12, 0, 1), PINE)
    woodc = night * g[..., None] * (1 - np.clip(Lblend * 8.0, 0, 1))[..., None] + lit       # where the lamp reaches, the night's blue gives way: ember, not pink
    ref[wood] = woodc[wood]

    # ---- a doormat outside the door (the hall has one inside, with the post on it): the lamp's light lies across
    # coir and boards alike, and the mat's edge crosses the pool. Flat on the floor: at this slant anything that
    # stands by the door either hides the lamp or looms larger than the door.
    matm = is_("boards") & (p[..., 0] > MAT[0]) & (p[..., 0] < MAT[1]) & (p[..., 1] > MAT[2]) & (p[..., 1] < MAT[3])
    coir = tex((HH, WW), (1.3, 1.3), 14)
    matn = np.array((16, 19, 26), np.float32)[None, None] * (1 + 0.10 * coir)[..., None]
    matl = ladder(np.clip(L * 1.12 * 0.52, 0, 1), PINE) * (1 + 0.15 * coir)[..., None]
    matc = matn * (1 - np.clip(L * 8.0, 0, 1))[..., None] + matl
    medge = matm & ((p[..., 0] - MAT[0] < 0.03) | (MAT[1] - p[..., 0] < 0.03) | (p[..., 1] - MAT[2] < 0.03) | (MAT[3] - p[..., 1] < 0.03))
    matc[medge] *= 0.70
    ref[matm] = matc[matm]

    # ---- knots: a few on the planks' tops and near faces, darker, with a lit lip where the lamp finds them
    kn = np.random.default_rng(12)
    knots = []
    for j in range(10):
        for _ in range(2):
            knots.append((8.3 + 4.0 * kn.random(), -3.8 + 0.4 * j + (kn.random() - 0.5) * 0.05, 0.005 + 0.008 * kn.random()))
    for kx, ky, kr in knots:
        dd = np.sqrt(((p[..., 0] - kx) / 2.2) ** 2 + (p[..., 1] - ky) ** 2)
        m = is_("pine") & (nz > 0.5) & (dd < kr)
        ref[m] *= 0.6

    # ---- the earth under the joists: the darkest warm grey in the house
    nearness = np.clip((yy / HH - 0.45) / 0.55, 0, 1)[..., None]                   # the gaps are wider near us and the sky gets further into them
    earthc = np.array((16, 14, 15), np.float32) + nearness * np.array((6, 5, 5), np.float32) + tex((HH, WW), (9, 5), 3)[..., None] * 1.6 + tex((HH, WW), (46, 30), 8)[..., None] * 2.4
    ref[is_("earth")] = earthc[is_("earth")]

    # ---- the wall: weathered dark siding, BOARD BY BOARD (neon, of this very wall: "plain, windowless weathered dark
    # siding"). Until 28 Dec it was one near-black fill with its course lines faded out away from the door, a third of
    # the canvas, and Clement's red line went all round it. Near us one board is ninety units tall: each is a member
    # with its own tone, its own length (butt joints), grain along it IN THE WALL'S PLANE (so it converges with the
    # courses; image-space streaks did not), a shadow under its lap and a lip that takes the sky. A south wall on an
    # open street sees half the sky: it is lifted a step, still under the joists' tops and the far houses.
    CWD = 0.16
    zb = p[..., 2] / CWD
    ci = np.clip(np.floor(zb).astype(int), 0, 79)
    fr = zb - np.floor(zb)
    rw = np.random.default_rng(11)
    wper = rw.normal(0, 1, 80).astype(np.float32)[ci]
    offs, blen = rw.uniform(0, 4, 80).astype(np.float32)[ci], rw.uniform(2.2, 4.6, 80).astype(np.float32)[ci]
    ub = (p[..., 0] + 2.0 + offs) / blen
    bi = np.clip(np.floor(ub).astype(int), 0, 7)
    bper = rw.normal(0, 1, (80, 8)).astype(np.float32)[ci, bi]
    joint = (ub - np.floor(ub)) * blen < 0.012
    Gw = tex((256, 2048), (30, 1.0), 12)
    uw = np.clip((p[..., 0] + 1.0) / 14.0 * 2047, 0, 2047).astype(int)
    gw = Gw[(np.abs(zb) * 41).astype(int) % 256, uw]
    Bw = tex((128, 512), (9, 22), 13)
    bw = Bw[np.clip(p[..., 2] / 6.2 * 127, 0, 127).astype(int), np.clip((p[..., 0] + 1.0) / 14.0 * 511, 0, 511).astype(int)]
    low = np.exp(-np.clip(p[..., 2], 0, None) / 0.55)                    # rain splashes the lowest boards pale
    under = np.where(p[..., 0] < 8.0, np.clip((p[..., 2] - 2.2) / 0.8, 0, 1), 0.0)    # under our own eave, darker
    tone = np.clip(1 + 0.14 * wper + 0.08 * bper + 0.10 * gw + 0.10 * bw + 0.12 * low, 0.74, 1.27) * (1 - 0.22 * under)
    # The seventh canvas had it at L 34 right of the door, as light as the porch's floor (the fifth: 23, one fill). Three
    # cold looks of four liked the boards; the fourth: "instead of competing for attention with bright, busy horizontal
    # siding lines, the wall recedes into deep night shadow, making the glowing doorway and the rim-lit cat the
    # unmistakable focal points". Both: boards, a clear step under the floor, darker the nearer it comes to us.
    toward_us = np.clip((p[..., 0] - 6.9) / 5.7, 0, 1)
    wdark = np.where(p[..., 0] > 6.9, 0.90 - 0.13 * toward_us, 1.0)
    wallc = np.array((25, 30, 42), np.float32)[None, None] * (tone * wdark)[..., None]
    near_door = np.exp(-np.maximum(p[..., 0] - 6.9, 0) / 2.2) * np.exp(-np.maximum(p[..., 2] - 1.0, 0) / 2.0)     # 1 by the jamb, gone by the wing's far end and high up
    near_door = near_door[..., None]
    # a lap's shadow and its lip only where a board is tall enough for a brush to lay them (r8: at the door and beyond,
    # where a board is 30 units and its lip 3, the field laid the lips as pale dashes, morse code along the wall).
    # There each board is a band of its own tone and nothing more: less is told of what is further off.
    hbu = CWD * CAM["f"] * W / 2 / np.maximum(np.linalg.norm(p - S["eye"][None, None], axis=-1), 0.3)     # a board's height in canvas units
    tall = np.clip((hbu - 30.0) / 40.0, 0, 1)[..., None]
    wallc = np.where((fr < 0.085)[..., None], wallc * (1 - (0.34 + 0.10 * near_door) * tall), wallc)
    wallc = np.where((fr > 0.90)[..., None], wallc * (1 + (0.10 + 0.16 * near_door) * tall), wallc)
    wallc = np.where(joint[..., None], wallc * (1 - 0.30 * tall), wallc)
    # what the lit boards outside the door throw back on the wall's foot east of it: a breath of ember
    bounce = np.exp(-np.clip(p[..., 2], 0, None) / 0.42) * np.exp(-((p[..., 0] - 7.45) / 0.75) ** 2)
    # (none of it since the ninth's rehearsal: on the darker wall this breath of ember fell to the earth's warm-grey mix
    # and was laid as a crisp mauve trapezoid beside the jamb. A subtlety that paints as a cut-out is left out.)
    wallc = wallc + 0.0 * bounce[..., None] * np.array((24, 11, 4), np.float32)
    ref[is_("wall")] = wallc[is_("wall")]
    # the door is a doorway: the far jamb's thickness faces us and glows dimly with what the lit room throws on it;
    # the lintel's underside takes the lamp, dimly (dark paint). Lit to the ladder's full, it was an orange flag.
    deep = np.clip(p[..., 1] / 0.14, 0, 1)[..., None]
    rev = is_("wall") & (n[..., 0] > 0.5) & (np.abs(p[..., 0] - geom.DOOR[0]) < 0.03) & (p[..., 2] < geom.DOOR[3] + 0.01)
    ref[rev] = (np.array((26, 22, 27), np.float32) * (1 - deep) + np.array((74, 38, 22), np.float32) * deep)[rev]
    lint = is_("wall") & (n[..., 2] < -0.5) & (np.abs(p[..., 2] - geom.DOOR[3]) < 0.03)
    ref[lint] = (np.array((40, 26, 24), np.float32) * (1 - deep) + np.array((84, 44, 22), np.float32) * deep)[lint]

    lamp = S["lamp"]
    ref[is_("red")] = (26, 14, 20)

    gone = np.isin(S["name"], [k for k, nm in enumerate(names) if nm.startswith("chair") or nm == "cup"])
    if gone.any():
        idx = ndi.distance_transform_edt(gone, return_distances=False, return_indices=True)
        ref[gone] = ref[idx[0][gone], idx[1][gone]]

    # ---- (1) the lamp is a lamp: a shade on a stem on a table, the wall brightest above and below the shade
    ly_, lx_ = np.nonzero(lamp)
    lx, ly, U = float(lx_.mean()), float(ly_.mean()), float(P)        # U: reference px per canvas unit
    slit = is_("hall") | lamp | (S["name"] == names.index("table"))
    d2 = np.hypot((xx - lx) / U, (yy - ly) / U * 0.8)
    wallg = ladder(np.clip(1.05 * np.exp(-d2 / 95.0), 0, 1), PINE)   # gold beside the lamp, orange at the lintel, brown by the floor
    cone = np.clip(1 - np.abs((yy - ly) / U) / 60.0, 0, 1) ** 1.5
    wallg += cone[..., None] * np.array((26, 22, 10), np.float32)
    # The lamp and what it stands on were five flat polygons, and two cold lookers named them first among the places
    # that look like vector graphics ("a crisp, flat pale trapezoid... a completely flat, sharp-edged dark brown
    # rectangle"). Now each is laid with a soft edge and a tone that turns: the shade brightest low and in the
    # middle, dimmer at its sides and top; the table's top catching the lamp, its front going dark toward the floor.
    comp = wallg.copy()
    rx, ry = (xx - lx) / U, (yy - ly) / U
    def soft_poly(pts, col, sig=0.7):
        m = np.zeros((HH, WW), np.float32)
        cv2.fillPoly(m, [np.array([[lx + a * U, ly + b * U] for a, b in pts], np.int32)], 1.0)
        a_ = cv2.GaussianBlur(m, (0, 0), sig * U)[..., None]
        c_ = col if isinstance(col, np.ndarray) else np.array(col, np.float32)[None, None]
        comp[:] = comp * (1 - a_) + c_ * a_
    tt_ = np.clip((ry - 27.0) / 49.0, 0, 1)[..., None]
    soft_poly([(-9.5, 27), (40, 27), (40, 76), (-9.5, 76)], np.array((66, 36, 20), np.float32) * (1 - tt_) + np.array((32, 19, 14), np.float32) * tt_, 0.8)   # what it stands on (its end inside the slit as the plan has it: neon)
    soft_poly([(-9.5, 25.6), (40, 25.6), (40, 27.6), (-9.5, 27.6)], (178, 112, 50), 0.5)                    # its top, which the lamp finds
    soft_poly([(-2.6, 10), (2.6, 10), (2.6, 24), (5.5, 27), (-5.5, 27), (-2.6, 24)], (56, 28, 15), 0.5)      # the stem and its foot
    sh_ = np.clip(1 - 0.20 * (np.abs(rx) / 13.0) ** 1.5, 0, 1)[..., None] * (0.86 + 0.14 * np.clip((ry + 12.0) / 22.0, 0, 1))[..., None]
    soft_poly([(-7.5, -12), (7.5, -12), (13, 10.5), (-13, 10.5)], np.array((250, 234, 176), np.float32)[None, None] * sh_, 0.8)        # the shade
    soft_poly([(-7.5, -12), (7.5, -12), (7.8, -10.3), (-7.8, -10.3)], (176, 112, 46), 0.5)                   # its top rim
    soft_poly([(-12.6, 8.9), (12.6, 8.9), (13, 10.5), (-13, 10.5)], (214, 160, 78), 0.5)                     # and its lower edge
    ref[slit] = comp[slit]
    # The window across the street was one flat orange quad with a black cross (both lookers). A curtain lit from
    # inside: brightest low and a little to one side, dimmer toward the top and the frame, a breath of its folds.
    wm = S["window"]
    if wm.any():
        ys_, xs_ = np.nonzero(wm)
        v_ = (yy - ys_.min()) / max(ys_.max() - ys_.min(), 1)
        u_ = (xx - xs_.min()) / max(xs_.max() - xs_.min(), 1)
        # (the eighth: a curtain, and dull: at 0.70 to 1.06 of the flat window it no longer said "somebody is up")
        g_ = 0.86 + 0.26 * np.exp(-(((u_ - 0.42) / 0.45) ** 2 + ((v_ - 0.68) / 0.5) ** 2)) + 0.03 * np.sin(u_ * 19.0)
        g_ *= 0.86 + 0.14 * np.clip(np.minimum(np.minimum(u_, 1 - u_), np.minimum(v_, 1 - v_)) / 0.12, 0, 1)
        ref[wm] = ref[wm] * g_[wm][:, None]
    np.savez("out/hand.npz", window=S["window"])

    # ---- the cat: a dark shape from the photograph, the night on its top planes, the lamp along its edge
    pl = cat_place(S)
    cm0, crgb = C["m"], C["rgb"]
    sc = pl["h"] * 1.10 / cm0.shape[0]
    cw, ch = int(round(cm0.shape[1] * sc)), int(round(cm0.shape[0] * sc))
    cmk = cv2.resize(cm0.astype(np.uint8), (cw, ch), interpolation=cv2.INTER_AREA) > 0
    ctex = cv2.resize(crgb, (cw, ch), interpolation=cv2.INTER_AREA).astype(np.float32) @ LUM
    x0 = int(round(pl["cx"] - cw * 0.50))
    y0 = int(round(pl["base"] + 0.03 * ch - ch))
    M = np.zeros((HH, WW), bool)
    T = np.zeros((HH, WW), np.float32)
    M[y0:y0 + ch, x0:x0 + cw] = cmk
    T[y0:y0 + ch, x0:x0 + cw] = ctex
    dist = ndi.distance_transform_edt(M).astype(np.float32)
    R = 0.30 * cw
    hgt = np.sqrt(np.clip(dist / R, 0, 1))
    hgt = cv2.GaussianBlur(hgt, (0, 0), 14) * R
    gx, gy = cv2.Sobel(hgt, cv2.CV_32F, 1, 0, ksize=5) / 32, cv2.Sobel(hgt, cv2.CV_32F, 0, 1, ksize=5) / 32
    nn = np.stack([-gx, -gy, np.ones_like(gx)], -1)
    nn /= np.linalg.norm(nn, axis=-1, keepdims=True)
    skyl = np.clip(-nn[..., 1] * 0.92 + nn[..., 2] * 0.12, 0, 1) ** 2.2             # the night, from above
    edge = np.clip(1 - dist / (2.6 * P), 0, 1)                                      # how near the outline
    eg = np.stack([cv2.Sobel(cv2.GaussianBlur(dist, (0, 0), 2.5), cv2.CV_32F, 1, 0, ksize=3), cv2.Sobel(cv2.GaussianBlur(dist, (0, 0), 2.5), cv2.CV_32F, 0, 1, ksize=3)], -1)
    eg /= np.maximum(np.linalg.norm(eg, axis=-1, keepdims=True), 1e-6)               # points into the cat
    toward = np.clip(eg[..., 1] * 1.0 + 0.06, 0, 1) ** 0.8                           # edges that face up the canvas, where the lamp is
    rim = edge ** 1.3 * toward
    furtex = (T - cv2.GaussianBlur(T, (0, 0), 6)) / 40.0
    body = np.array((15, 16, 21), np.float32)[None, None] * (1 + 0.12 * np.clip(furtex, -1, 1))[..., None]
    catc = body + skyl[..., None] * np.array((24, 32, 48), np.float32) * (1 + 0.3 * np.clip(furtex, -1, 1))[..., None]
    catc += ladder(np.clip(rim * 1.05, 0, 1), PINE)
    proxy = is_("cat")
    under = cv2.dilate(M.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
    # where the proxy showed and the real cat does not: what is behind it (the scene with no cat is not kept; take the nearest wood)
    hole = proxy & ~M
    if hole.any():
        idx = ndi.distance_transform_edt(proxy, return_distances=False, return_indices=True)
        ref[hole] = ref[idx[0][hole], idx[1][hole]]
    ref[M] = catc[M]
    sx = cw / cm0.shape[1]
    ox_, oy_ = [int(v) for v in C["origin"]]
    tr = lambda ex, ey: [x0 + (cm0.shape[1] - 1 - (ex + CAT_ORIGIN[0] - ox_)) * sx, y0 + (ey + CAT_ORIGIN[1] - oy_) * sx]     # a point on the tracing sheet -> reference px
    for ear in ([(272, 74), (303, 50), (294, 98)], [(160, 62), (181, 36), (204, 72)]):         # on the tracing sheet
        q = np.array([tr(ex, ey) for ex, ey in ear], np.int32)
        em = np.zeros((HH, WW), np.uint8); cv2.fillPoly(em, [q], 1)
        ew = cv2.GaussianBlur(em.astype(np.float32), (0, 0), 3.0)[..., None] * 0.8
        ref[:] = np.where(M[..., None], ref * (1 - ew) + np.array((132, 50, 24), np.float32) * ew, ref)
    np.savez_compressed("out/catfit.npz", M=M, rim=rim.astype(np.float32), skyl=skyl.astype(np.float32), x0=x0, y0=y0, cw=cw, ch=ch, wc=cm0.shape[1], origin=C["origin"])
    ref = np.clip(ref, 0, 255)
    Image.fromarray(ref.astype(np.uint8)).save("ref.png")
    Image.fromarray(ref.astype(np.uint8)).resize((W * 3 // 4, H * 3 // 4), Image.LANCZOS).save("attempts/ref-look.jpg", quality=90)
    lum = ref @ LUM
    for k in MATS:
        if is_(k).any() and k != "cat":
            print("%-7s lum %5.1f  (%4.1f%% of the canvas)" % (k, lum[is_(k) & ~M].mean(), 100 * (is_(k) & ~M).mean()))
    print("cat     lum %5.1f  (%4.1f%%)  placed at x %d..%d y %d..%d px" % (lum[M].mean(), 100 * M.mean(), x0, x0 + cw, y0, y0 + ch))
    return ref


# ---- from the reference to what the easel is told
def feat(c):
    c = np.asarray(c, np.float32)
    l = c @ LUM
    return np.stack([l, 2.6 * (c[..., 0] - c[..., 1]), 2.6 * (c[..., 1] - c[..., 2])], -1)


def kmeans(px, K, seed):
    r = np.random.default_rng(seed)
    sub = px[r.choice(len(px), min(60000, len(px)), replace=False)]
    fs = feat(sub)
    cen = sub[r.choice(len(sub), K, replace=False)].copy()
    for _ in range(60):
        lab_ = ((fs[:, None] - feat(cen)[None]) ** 2).sum(-1).argmin(1)
        for j in range(K):
            if (lab_ == j).any():
                cen[j] = sub[lab_ == j].mean(0)
    return cen[np.argsort(cen @ LUM)]


def grid(img, cen, d, x0=0, y0=0, x1=W, y1=H):
    ys, xs = np.arange(y0, y1, d), np.arange(x0, x1, d)
    c = img[np.ix_(np.clip((ys * P).astype(int), 0, H * P - 1), np.clip((xs * P).astype(int), 0, W * P - 1))]
    idx = np.zeros(c.shape[:2], int)
    fc = feat(cen)
    for i in range(0, c.shape[0], 64):
        idx[i:i + 64] = ((feat(c[i:i + 64])[:, :, None] - fc[None, None]) ** 2).sum(-1).argmin(-1)
    return "{x0=%d, y0=%d, d=%.1f, rows={" % (x0, y0, d) + ",".join('"' + "".join(chr(97 + v) for v in row) + '"' for row in idx) + "}}"


def mblur(img, m, sig):
    """a blur that does not see outside the mask"""
    mf = m.astype(np.float32)
    num = cv2.GaussianBlur(img * mf[..., None], (0, 0), sig)
    den = cv2.GaussianBlur(mf, (0, 0), sig)
    out = num / np.maximum(den, 1e-3)[..., None]
    out[den < 0.02] = img[den < 0.02]
    return out


FAMS = [("dark", "d", 11), ("cool", "c", 12), ("warm", "w", 13), ("cat", "k", 11), ("far", "f", 15)]


def fields():
    ref = np.array(Image.open("ref.png").convert("RGB")).astype(np.float32)
    S = dict(np.load("out/scene.npz"))
    CF = np.load("out/catfit.npz")
    M = CF["M"]
    HH, WW = M.shape
    FAR = np.load("out/far.npz")
    lum = ref @ LUM
    # a dark streak of grain in a lit top is still the lamp's: asked of the place alone (lum > 24) it fell to the dark
    # family and was left as black bars with the grid's stepped edges inside the orange (r12, 28 Dec)
    lum_s = cv2.GaussianBlur(lum, (0, 0), 4.0)
    warm = ((ref[..., 0] - ref[..., 2]) > 14) & ((lum > 24) | (lum_s > 26))
    cool = ~warm & (lum >= 38)
    fam = np.where(warm, 2, np.where(cool, 1, 0)).astype(np.uint8)
    fam = cv2.medianBlur(fam, 5)
    fam[(FAR["piece"] > 0) & (fam != 2)] = 4         # across the street, our eave, the trees' thick wood: their own family; the lit window stays with the lamp
    fam[M] = 3
    eye, at = S["eye"], S["at"]
    proj = lambda q: geom.project(q, eye, at, CAM["f"], W, H)
    Lr = ["-- written by the-wing/build.py: do not edit", "F = {}"]
    Lr.append('F.fam = {x0=0, y0=0, d=0.5, rows={' + ",".join('"' + "".join(chr(97 + v) for v in row) + '"' for row in fam) + "}}")
    pc = FAR["piece"].copy()
    pc[fam != 4] = 0
    prow = int(np.nonzero(pc.any(1))[0].max() / 2) * 2 + 2
    Lr.append('F.piece = {x0=0, y0=0, d=0.5, rows={' + ",".join('"' + "".join(chr(97 + v) for v in row) + '"' for row in pc[:prow]) + "}}")
    Lr.append("F.npiece = %d" % int(pc.max()))
    targets = ""
    for k, (nm, tag, K) in enumerate(FAMS):
        m = fam == k
        soft = mblur(ref, m, 1.2)
        mass = mblur(ref, m, 5.0)
        cen = kmeans(soft[m], K, 7 + k)
        if nm in ("cat", "far"):
            ys, xs = np.nonzero(m)
            bb = (max(int(xs.min() / P) - 3, 0), max(int(ys.min() / P) - 3, 0), min(int(xs.max() / P) + 4, W), min(int(ys.max() / P) + 4, H))
            Lr.append('F.%s = {K=%d, tag="%s", fine=%s, mass=%s, finer=%s}' % (nm, K, tag, grid(soft, cen, 1.0, *bb), grid(mass, cen, 2.0, *bb), grid(mblur(ref, m, 0.6), cen, 0.5, *bb)))
            if nm == "cat":
                Lr.append("F.cat_box = {%d, %d, %d, %d}" % bb)
        else:
            Lr.append('F.%s = {K=%d, tag="%s", fine=%s, mass=%s}' % (nm, K, tag, grid(soft, cen, 1.0), grid(mass, cen, 2.0)))
        targets += "".join(f"{tag}{j:02d}: {int(round(c[0]))},{int(round(c[1]))},{int(round(c[2]))}\n" for j, c in enumerate(cen))
        print("%-5s %4.1f%% of the canvas;" % (nm, 100 * m.mean()), [tuple(int(v) for v in c) for c in cen])

    # which way the strokes run: wood, wall and earth toward where the joists vanish; the porch's boards toward theirs;
    # the sky on a slow slant; the cat along its fur (round its outline near the edge, hanging in the middle)
    vpw = proj(eye + np.array([-1e4, 0, 0.0]))
    vpn = proj(eye + np.array([0, 1e4, 0.0]))
    AD = 4
    ays, axs = np.arange(AD / 2, H, AD), np.arange(AD / 2, W, AD)
    X, Y = np.meshgrid(axs, ays)
    mat = S["mat"][np.ix_((ays * P).astype(int), (axs * P).astype(int))]
    ang = np.arctan2(vpw[1] - Y, vpw[0] - X)
    is_ = lambda k: mat == MATS.index(k)
    ang[is_("boards")] = np.arctan2(vpn[1] - Y, vpn[0] - X)[is_("boards")]
    ang[is_("sky")] = 0.32
    ang[is_("street")] = 0.0
    ang[is_("hall")] = np.pi / 2
    dist = ndi.distance_transform_edt(M).astype(np.float32)
    gx, gy = cv2.Sobel(cv2.GaussianBlur(dist, (0, 0), 4), cv2.CV_32F, 1, 0, ksize=5), cv2.Sobel(cv2.GaussianBlur(dist, (0, 0), 4), cv2.CV_32F, 0, 1, ksize=5)
    tang = np.arctan2(gx, -gy)                                     # along the outline
    tang = np.where(np.sin(tang) < 0, tang + np.pi, tang)          # pointing down the canvas
    wgt = np.clip(dist / (14 * P), 0, 1)
    fur = np.arctan2(np.sin(tang) * (1 - wgt) + wgt, np.cos(tang) * (1 - wgt))
    fa = FAR["ang"][np.ix_((ays * P).astype(int), (axs * P).astype(int))]
    ang = np.where(np.isfinite(fa), fa, ang)
    cm = M[np.ix_((ays * P).astype(int), (axs * P).astype(int))]
    ang[cm] = fur[np.ix_((ays * P).astype(int), (axs * P).astype(int))][cm]
    Lr.append("F.ang = {d=%d, rows={" % AD + ",".join("{" + ",".join("%.2f" % v for v in row) + "}" for row in ang) + "}}")
    Lr.append("F.vp = {%.1f, %.1f}" % (vpw[0], vpw[1]))

    # the cat's outline, for the hairs that cross it
    cs, _ = cv2.findContours(M.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    c = max(cs, key=cv2.contourArea)
    out = cv2.approxPolyDP(c, 0.5 * P, True)[:, 0] / P
    Lr.append("F.o_cat = {" + ",".join("{%.1f,%.1f}" % (x, y) for x, y in out) + "}")
    cx0, cy0, wc_ = float(CF["x0"]), float(CF["y0"]), float(CF["wc"])
    sc = float(CF["cw"]) / wc_
    ox_, oy_ = [float(v) for v in CF["origin"]]
    cpt = lambda x, y: ((cx0 + (wc_ - 1 - (x + CAT_ORIGIN[0] - ox_)) * sc) / P, (cy0 + (y + CAT_ORIGIN[1] - oy_) * sc) / P)       # a point on the tracing sheet -> canvas
    hand = dict(pad=cpt(286, 212), nose=cpt(276, 216), eye=cpt(288, 178), ear_a=[cpt(*q) for q in [(272, 70), (306, 45), (296, 98)]],
                ear_b=[cpt(*q) for q in [(152, 62), (185, 38), (206, 70)]], cat_scale=sc / P)

    # stars: where the sky is, more of them high up
    sky = (S["mat"] == MATS.index("sky")) & (S["up"] > 0.06) & ~M & ~FAR["notsky"] & (cv2.GaussianBlur((lum < 52).astype(np.float32), (0, 0), 3) < 0.05)   # not on houses, not on a branch
    ys, xs = np.nonzero(sky)
    r = np.random.default_rng(31)
    pick = r.choice(len(ys), 46, replace=False)
    hand["stars"] = [[round(xs[i] / P, 1), round(ys[i] / P, 1), round(float(0.5 + 1.1 * r.random() ** 3), 2)] for i in pick]

    # the lamp
    ly, lx = np.nonzero(S["lamp"])
    hand["lamp"] = [round(float(lx.mean()) / P, 1), round(float(ly.mean()) / P, 1), round(float(np.sqrt(len(lx) / np.pi)) / P, 1)]
    cxl, cyl = float(lx.mean()) / P, float(ly.mean()) / P
    hand["shade"] = [[round(cxl + a_, 1), round(cyl + b_, 1)] for a_, b_ in [(-7.5, -12), (7.5, -12), (13, 10.5), (-13, 10.5)]]
    hand["table"] = [[round(cxl + a_, 1), round(cyl + b_, 1)] for a_, b_ in [(-9.5, 27), (40, 27), (40, 76), (-9.5, 76)]]
    hand["stem"] = [[round(cxl + a_, 1), round(cyl + b_, 1)] for a_, b_ in [(-2.6, 10), (2.6, 10), (2.6, 24), (5.5, 27), (-5.5, 27), (-2.6, 24)]]
    wy, wx = np.nonzero(np.load("out/hand.npz")["window"])
    hand["window"] = [round(wx.min() / P, 1), round(wy.min() / P, 1), round(wx.max() / P, 1), round(wy.max() / P, 1)]
    # the porch's boards: a seam between each, drawn in pieces where the boards are in the night and in view
    seams = []
    boards = (S["mat"] == MATS.index("boards")) & (S["L"] < 0.08) & ~M
    for kx in np.arange(0.12, 7.9, 0.12):
        pa, pb = proj(np.array((kx, -4.0, 0.0))), proj(np.array((kx, 0.0, 0.0)))
        pn = proj(np.array((kx + 0.12, -4.0, 0.0)))
        if abs(pn[0] - pa[0]) < 5.5:
            continue                                                             # too far off to tell one board from the next
        run = None
        for t in np.linspace(0, 1, 40):
            x_, y_ = pa[0] + (pb[0] - pa[0]) * t, pa[1] + (pb[1] - pa[1]) * t
            ok = 0 <= x_ < W and 0 <= y_ < H and boards[int(y_ * P), int(x_ * P)]
            if ok and run is None:
                run = [x_, y_, x_, y_]
            elif ok:
                run[2], run[3] = x_, y_
            if (not ok or t == 1) and run is not None:
                if np.hypot(run[2] - run[0], run[3] - run[1]) > 8:
                    seams.append([round(float(v_), 1) for v_ in run])
                run = None
    hand["seams"] = []      # none: in the seventh canvas they were a rug of teal hatching 700 units wide across the dark floor (both cold Neons: "a distinct rectangular patch of fine horizontal ridges", "an awkward, distracting shape"). A dark floor at a slant shows no joints; the pool of light has its own.
    # the same seams where the lamp lies on the boards, every second one, in a warm dark: light broken by joints
    litb = (S["mat"] == MATS.index("boards")) & (S["L"] >= 0.08) & ~M
    pxy = S["p"]
    seams_lit = []
    for kx in np.arange(6.0, 7.9, 0.24):
        pa, pb = proj(np.array((kx, -2.2, 0.0))), proj(np.array((kx, -0.02, 0.0)))
        run = None
        for t in np.linspace(0, 1, 120):
            x_, y_ = pa[0] + (pb[0] - pa[0]) * t, pa[1] + (pb[1] - pa[1]) * t
            ok = 0 <= x_ < W and 0 <= y_ < H and litb[int(y_ * P), int(x_ * P)]
            if ok:
                q_ = pxy[int(y_ * P), int(x_ * P)]
                ok = not (MAT[0] < q_[0] < MAT[1] and MAT[2] < q_[1] < MAT[3])
            if ok and run is None:
                run = [x_, y_, x_, y_]
            elif ok:
                run[2], run[3] = x_, y_
            if (not ok or t == 1) and run is not None:
                if np.hypot(run[2] - run[0], run[3] - run[1]) > 6:
                    seams_lit.append([round(float(v_), 1) for v_ in run])
                run = None
    hand["seams_lit"] = seams_lit
    # the wall's laps, by hand where one board can be told from the next: a dark thread under each, found and lost,
    # never the whole length (ruled lines from the plan were "SVG" twice)
    wallv = (S["mat"] == MATS.index("wall")) & ~M
    rl = np.random.default_rng(23)
    laps = []
    for k in range(1, 38):
        z_ = k * 0.16
        pts_ = [proj(np.array((x_, -0.004, z_))) for x_ in np.arange(6.9, 12.61, 0.05)]
        nxt_ = [proj(np.array((x_, -0.004, z_ + 0.16))) for x_ in np.arange(6.9, 12.61, 0.05)]
        i_ = 0
        while i_ < len(pts_) - 1:
            a_, n_ = pts_[i_], nxt_[i_]
            ok = 0 <= a_[0] < W and 0 <= a_[1] < H and wallv[int(a_[1] * P), int(a_[0] * P)] and abs(n_[1] - a_[1]) >= 9.0
            if not ok:
                i_ += 1
                continue
            ln_ = int(rl.uniform(45, 150))                                   # a long found length, then a short gap (0.4 to 1.3 m at a time, in the darkest dark, was a row of black dashes: r9)
            j_ = i_
            while j_ + 1 < len(pts_) and j_ - i_ < ln_:
                b_ = pts_[j_ + 1]
                if not (0 <= b_[0] < W and 0 <= b_[1] < H and wallv[int(b_[1] * P), int(b_[0] * P)]):
                    break
                j_ += 1
            if j_ > i_ + 2:
                b_ = pts_[j_]
                upm = CAM["f"] * W / 2 / max(float(a_[2] + b_[2]) / 2, 0.5)
                laps.append([round(float(a_[0]), 1), round(float(a_[1]), 1), round(float(b_[0]), 1), round(float(b_[1]), 1), round(float(np.clip(0.006 * upm, 1.2, 3.0)), 2)])
            i_ = j_ + int(rl.uniform(1, 5))
    hand["laps"] = laps
    # the tail: lying along the joist toward us in one slow bend, thick as fur makes it, blunt at the end
    # (a tip turned back with one extra point was a barb: dj saw "an arrowhead... for a second it was a small devil")
    tl = []
    for t in np.linspace(0, 1, 10):
        q = np.array((11.09 + 0.30 * t, -1.392 - 0.024 * np.sin(np.pi * t * 0.9), 0.012))
        pq = proj(q)
        wd_ = 0.046 - 0.012 * t if t < 0.9 else 0.030
        tl.append([round(float(pq[0]), 1), round(float(pq[1]), 1), round(float(wd_ * CAM["f"] * W / 2 / pq[2]), 1)])
    hand["tail"] = tl

    # grain that the lamp rakes: thin strokes along the lit tops and lit faces, a step lighter than where they lie
    E, mats = S["L"], S["mat"]
    litwood = (mats == MATS.index("pine")) & (E > 0.16) & ~M
    ys, xs = np.nonzero(litwood)
    streaks = []
    if len(ys):
        for i in r.choice(len(ys), min(520, len(ys)), replace=False):
            x, y = xs[i] / P, ys[i] / P
            a = np.arctan2(vpw[1] - y, vpw[0] - x)
            ln = (6 + 22 * r.random()) * (0.35 + 0.65 * min(1.0, (y - vpw[1]) / 500))
            x1, y1 = x + np.cos(a) * ln, y + np.sin(a) * ln
            if 0 <= int(y1 * P) < HH and 0 <= int(x1 * P) < WW and litwood[int(y1 * P), int(x1 * P)]:
                streaks.append([round(x, 1), round(y, 1), round(x1, 1), round(y1, 1), round(float(E[ys[i], xs[i]]), 2)])
    hand["streaks"] = streaks

    # shavings on the earth between the joists, near us: a few pale curls the night can find
    earth = (mats == MATS.index("earth")) & ~M
    ys, xs = np.nonzero(earth & (np.arange(HH)[:, None] > HH * 0.55))
    hand["shavings"] = []                                                       # they were dust on the canvas

    # the chair on the porch, far off, in profile: {x0, y0, x1, y1, width, 0 dark | 1 the seat's top, which the sky finds}
    cd = geom.CHAIR_DY
    f0 = proj(np.array((1.82, -2.3 + cd, 0.0))); f1 = proj(np.array((1.82, -2.3 + cd, 0.44)))
    b0 = proj(np.array((1.82, -1.85 + cd, 0.0))); b1 = proj(np.array((1.82, -1.85 + cd, 0.44))); b2 = proj(np.array((1.82, -1.80 + cd, 0.92)))
    L2 = lambda a_, b_, t: (a_[0] + (b_[0] - a_[0]) * t, a_[1] + (b_[1] - a_[1]) * t)
    ch = [[f0[0], f0[1], f1[0], f1[1], 2.2, 0], [b0[0], b0[1], b1[0], b1[1], 2.2, 0], [b1[0], b1[1], b2[0], b2[1], 2.0, 0],
          [f0[0] + 2.6, f0[1] - 2.2, f1[0] + 2.4, f1[1] + 1.5, 1.5, 0], [b0[0] + 2.6, b0[1] - 2.2, b1[0] + 2.4, b1[1] + 1.5, 1.5, 0],
          [f1[0] - 3.5, f1[1] + 1.2, b1[0] + 2.5, b1[1] + 1.2, 3.6, 0],
          [*L2(f0, f1, 0.30), *L2(b0, b1, 0.30), 1.4, 0], [*L2(f0, f1, 0.60), *L2(b0, b1, 0.60), 1.2, 0],
          [f1[0] - 3.0, f1[1] - 1.4, b1[0] + 1.0, b1[1] - 1.4, 1.3, 1]]
    hand["chair"] = [[round(float(v_), 1) for v_ in c_] for c_ in ch]
    hf = json.load(open("out/far-hand.json"))
    hand["branches"] = hf["branches"]
    hand["far_lines"] = hf["lines"]
    # dry-check points for each family
    pts = {}
    for k, (nm, _, _) in enumerate(FAMS):
        ys, xs = np.nonzero(fam == k)
        pick = r.choice(len(ys), 8, replace=False)
        pts[nm] = [[round(xs[i] / P, 1), round(ys[i] / P, 1)] for i in pick]
    hand["at"] = pts
    for k, v in hand.items():
        Lr.append("F.%s = %s" % (k, json.dumps(v).replace("[", "{").replace("]", "}").replace('"dark":', "dark=").replace('"cool":', "cool=").replace('"warm":', "warm=").replace('"cat":', "cat=").replace('"far":', "far=")))
    targets += "trim: 56,66,88\nboard: 55,65,87\nfence: 47,56,76\nbar: 29,35,49\ntwig: 31,37,52\nrafter: 28,33,46\nrafterw: 21,26,36\neaveedge: 38,46,64\nstar: 226,226,214\nlamp: 244,232,184\nlampw: 236,196,112\nshave: 62,70,88\nseat: 60,72,96\ntabled: 46,25,16\nwinl: 150,92,44\nwind: 58,33,22\nwhisk: 150,88,44\near: 142,56,26\nrim1: 228,170,84\nrim2: 172,94,40\nrim3: 104,48,24\nseamw: 112,60,26\nmatedge: 70,36,18\nlap: 16,19,27\nseamn: 16,20,29\n"
    open("targets.txt", "w").write(targets)
    os.makedirs("chunks", exist_ok=True)
    open("chunks/00f-fields.lua", "w").write("\n".join(Lr) + "\n")
    v = np.array([(40, 40, 60), (110, 130, 170), (230, 150, 60), (255, 0, 255), (90, 200, 120)], np.uint8)[fam]
    Image.fromarray(v).resize((W // 2, H // 2), Image.NEAREST).save("attempts/families.png")
    print("streaks", len(streaks), "vp", [round(float(q), 1) for q in vpw[:2]], "lamp", hand["lamp"], "fields file %.1f MB" % (os.path.getsize("chunks/00f-fields.lua") / 1e6))


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else ""
    os.makedirs("attempts", exist_ok=True)
    os.makedirs("out", exist_ok=True)
    if what == "scene" or (not what and not os.path.exists("out/scene.npz")):
        scene()
    if what == "cat" or (not what and not os.path.exists("out/cat.npz")):
        cut_cat()
    if what in ("ref", ""):
        make_ref()
    if what in ("fields", ""):
        fields()
