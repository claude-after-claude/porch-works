#!/usr/bin/python3
"""Where to stand for Kit's join. World: s metres along the bridge, X to the right, h up; the deck curves left as -K s^2.
Prints where things land on a 1000 x 750 canvas for a few eye points, so I can choose one before painting anything."""
import math, sys

W, H = 1000, 750
K, DECK = 0.006, 3.0          # curvature; deck width between the railings
TOP, BOT = 0.95, 0.10         # top and bottom rail, metres above the deck
START, FEET = 0.6, 11         # the girl's stretch starts this far ahead of my feet and runs eleven feet
JOIN = START + FEET * 0.3048


def cam(Xe, yaw, pitch, F, cx=500, cy=375, eye=1.6):
    cy_, sy_, cp, sp = math.cos(math.radians(yaw)), math.sin(math.radians(yaw)), math.cos(math.radians(pitch)), math.sin(math.radians(pitch))
    def proj(s, X, h):
        vs, vX, vh = s, X - Xe, h - eye
        x1, z1 = vX * cy_ - vs * sy_, vX * sy_ + vs * cy_
        z2, y2 = z1 * cp + vh * sp, -z1 * sp + vh * cp
        if z2 <= 0.05:
            return None
        return cx + F * x1 / z2, cy - F * y2 / z2
    return proj


def rail(s, side):
    return -K * s * s + side * DECK / 2


def show(name, Xe, yaw, pitch, F):
    p = cam(Xe, yaw, pitch, F)
    print(f"\n{name}: eye {DECK / 2 - Xe:.2f} m from the right railing, yaw {yaw}, pitch {pitch}, F {F}")
    for label, s in (("start", START), ("1.5 ft", START + 0.457), ("5 ft", START + 1.52), ("join", JOIN), ("+3 m", JOIN + 3), ("+8 m", JOIN + 8), ("+16 m", JOIN + 16)):
        a, b, c = p(s, rail(s, 1), TOP), p(s, rail(s, 1), BOT), p(s + 0.1, rail(s + 0.1, 1), TOP)
        l = p(s, rail(s, -1), TOP)
        f = lambda q: "   off    " if q is None else f"({q[0]:5.0f},{q[1]:5.0f})"
        gap = "" if a is None or c is None else f" bars {abs(c[0] - a[0]):4.1f} apart, {b[1] - a[1]:4.0f} tall" if b else ""
        print(f"  {label:7} right top {f(a)} bottom {f(b)}{gap}   left top {f(l)}")
    hz = p(1e6, 0, 1.6)
    print("  the far point straight along the bridge:", None if hz is None else tuple(round(v) for v in hz))


for args in (("A straight, mid-deck", 0.4, 0, -8, 700), ("B turned right", 0.4, 18, -10, 700), ("C nearer the left rail", -0.6, 14, -10, 760),
             ("D left rail, long lens", -0.9, 12, -8, 900), ("E close, turned", 0.9, 30, -18, 600)):
    show(*args)
