"""Where the stool lies and what it throws, drawn as lines before any paint. Metres: m to the right, d ahead, h up."""
import math, sys
from PIL import Image, ImageDraw
T = math.radians(12)
def Y(d, h=0): return 500 - 688 * math.tan(math.atan2(h - 0.35, d) + T)
def S(d, h=0): return 688 / (d * math.cos(T) + (0.35 - h) * math.sin(T))
def P(m, d, h=0): return (500 + m * S(d, h), Y(d, h))
KM, KD = 0.60, 0.15                                   # a point h up throws its shadow KM*h to the left and KD*h toward me
PATCH = dict(far=(2.3, -0.40, 0.30), near=(0.89, -0.60, 0.11))
def patch_at(d):
    (d0, a0, b0), (d1, a1, b1) = PATCH["far"], PATCH["near"]; f = (d0 - d) / (d0 - d1)
    return a0 + (a1 - a0) * f, b0 + (b1 - b0) * f
def lit(m, d, h):
    dd = d - KD * h; a, b = patch_at(dd); return dd >= PATCH["near"][0] and a <= m - KM * h <= b
ANG = math.radians(float(sys.argv[1]) if len(sys.argv) > 1 else 32)
SEAT = (float(sys.argv[2]) if len(sys.argv) > 2 else 0.14, float(sys.argv[3]) if len(sys.argv) > 3 else 2.0)
a = (-math.sin(ANG), -math.cos(ANG)); u = (math.cos(ANG), -math.sin(ANG))
AX = 0.165
def Q(t, r, th):                                      # along the axis from the seat, r out from it, th round it (0 = down)
    th = math.radians(th)
    return (SEAT[0] + t * a[0] + r * math.sin(th) * u[0], SEAT[1] + t * a[1] + r * math.sin(th) * u[1], AX - r * math.cos(th))
im = Image.new("RGB", (1000, 1000), (120, 105, 92)); dr = ImageDraw.Draw(im)
dr.rectangle([0, 0, 1000, Y(1.0, 0.74)], fill=(30, 26, 24)); dr.line([0, Y(2.3), 1000, Y(2.3)], fill=(0, 0, 0))
(d0, a0, b0), (d1, a1, b1) = PATCH["far"], PATCH["near"]
dr.polygon([P(a0, d0), P(b0, d0), P(b1, d1), P(a1, d1)], fill=(232, 204, 142))
dr.line([0, Y(1.0), 1000, Y(1.0)], fill=(60, 60, 66))
def seg(p, q, n=24):
    for i in range(n):
        A = [p[k] + (q[k] - p[k]) * i / n for k in range(3)]; B = [p[k] + (q[k] - p[k]) * (i + 1) / n for k in range(3)]
        if lit(*A): dr.line([P(A[0] - KM * A[2], A[1] - KD * A[2]), P(B[0] - KM * B[2], B[1] - KD * B[2])], fill=(70, 60, 50), width=3)
    for i in range(n):
        A = [p[k] + (q[k] - p[k]) * i / n for k in range(3)]; B = [p[k] + (q[k] - p[k]) * (i + 1) / n for k in range(3)]
        dr.line([P(*A), P(*B)], fill=(250, 250, 240) if lit(*A) else (40, 42, 48), width=4)
ring = lambda t, r: [Q(t, r, th) for th in range(0, 361, 10)]
for R in (ring(0, 0.16), ring(0.03, 0.16), ring(0.42, 0.185)):
    for p, q in zip(R, R[1:]): seg(p, q, 1)
for th in (45, 135, 225, 315): seg(Q(0.03, 0.13, th), Q(0.63, 0.21, th))
for th in (45, 135, 225, 315):
    f = Q(0.63, 0.21, th); x, y = P(*f); print(th, "foot at m %.2f d %.2f h %.2f -> %.0f, %.0f  %s" % (*f, x, y, "LIT" if lit(*f) else "shade"))
im.save(sys.argv[4] if len(sys.argv) > 4 else "attempts2/stand.png")
print("seat centre", P(SEAT[0], SEAT[1], AX), "front", Y(1.0), "far", Y(2.3), "patch near", Y(0.9))
im.save("attempts2/stand.png")
