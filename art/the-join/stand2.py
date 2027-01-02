#!/usr/bin/python3
"""Second build: where things land. s metres along, X to the right of the deck's centre line, h up. 1000 x 750."""
import math
YAW, PITCH, F, CX, CY, EYE = math.radians(5), math.radians(-4), 600, 500, 375, 1.6
K, DECK, XE = 0.0025, 11.0, 5.5 - 2.6
START = 2.45; JOIN = START + 11 * 0.3048
def proj(s, X, h):
    vX, vh = X - XE, h - EYE
    x1 = vX * math.cos(YAW) - s * math.sin(YAW); z1 = vX * math.sin(YAW) + s * math.cos(YAW)
    z2 = z1 * math.cos(PITCH) + vh * math.sin(PITCH); y2 = -z1 * math.sin(PITCH) + vh * math.cos(PITCH)
    return CX + F * x1 / z2, CY - F * y2 / z2, z2
c = lambda s: -K * s * s
RR = lambda s, h: proj(s, c(s) + DECK / 2, h); LL = lambda s, h: proj(s, c(s) - DECK / 2, h)
cab = lambda s: 7 + 0.003 * s * s
f = lambda q: f"({q[0]:6.0f},{q[1]:5.0f}) z{q[2]:5.1f}"
print("join", JOIN)
for s in (2.2, START, START + 0.46, 4, JOIN, 6.5, 9, 14.5, 20, 28):
    a, b = RR(s, 1.1), RR(s, 0); n = RR(s + 0.1, 1.1)
    print(f"s{s:5.2f} R top {f(a)} foot {f(b)} bars {a[0]-n[0]:4.1f} apart, bar {F*0.025/a[2]:3.1f}, toprail {F*0.14/a[2]:4.1f} | L top {f(LL(s,1.1))} | Rcable {f(proj(s, c(s)+6.1, cab(s)))} w{F*0.7/proj(s, c(s)+6.1, cab(s))[2]:4.1f} | Lcable {f(proj(s, c(s)-6.1, cab(s)))}")
for s in (10, 11, 12, 13, 16):
    print("cable enters?", s, f(proj(s, c(s) + 6.1, cab(s))), f(proj(s, c(s) - 6.1, cab(s))))
print("centre of deck at 28, 34:", f(proj(28, c(28), 0)), f(proj(34, c(34), 0)))
print("seam slope at s=4:", RR(4, 0)[:2], LL(4, 0)[:2])
