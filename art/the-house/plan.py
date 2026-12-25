"""The house, as one plan in metres (x east, y north, z up), and a flat-tone mock of any room from it.

Every room's painting takes its geometry from here, so that what shows through a doorway is the next room as painted.
The projection is the one "Just left" used: a print's slanting rule, no vanishing point.

    uv run --no-project --with pillow --with shapely python plan.py hall          # writes mock/hall.png
    uv run --no-project --with pillow --with shapely python plan.py hall --lua    # writes hall/chunks/00b-geometry.lua
"""
import sys
from dataclasses import dataclass, field
from pathlib import Path
from PIL import Image, ImageDraw

H = 2.6            # wall height
DOOR_H = 2.05

# ---------------------------------------------------------------- the world
ITEMS = []         # (room, name, [(x, y, z), ...], colour, kind)
# kind: floor | mark (lies on a floor and covers it) | shade (a shadow lying on the marks) | light (a patch of light: in the mock only, covers nothing) | wall | thing
#       | ("decal", host): lies on the thing whose name starts with host (a board on a table, a pinboard on a wall)


def poly(room, name, pts, col, kind="thing"):
    ITEMS.append((room, name, [tuple(map(float, p)) for p in pts], col, kind))


def floor(room, x0, y0, x1, y1, col, z=0.0, name="floor"):
    poly(room, name, [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], col, "floor")


THICK = 0.14       # a wall's thickness: what makes an opening read as one


def wall(room, name, p0, p1, col, openings=(), z0=0.0, z1=H, inward=None, reveal=None):
    """A wall from p0 to p1 (x, y), with openings [(s0, s1, zlo, zhi)] measured in metres along it from p0.
    `inward` is the (x, y) direction pointing into the room: the wall is only drawn when its inner face is seen.
    Each opening gets its reveals (the wall's thickness seen in the opening) and its threshold or sill, in `reveal`."""
    (xa, ya), (xb, yb) = p0, p1
    L = ((xb - xa) ** 2 + (yb - ya) ** 2) ** 0.5
    t = ((xb - xa) / L, (yb - ya) / L)
    def at(s, z, out=0.0):
        ox, oy = (-inward[0] * out, -inward[1] * out) if inward else (0, 0)
        return (xa + t[0] * s + ox, ya + t[1] * s + oy, z)
    def rect(s0, s1, zlo, zhi, tag):
        if s1 - s0 > 1e-6 and zhi - zlo > 1e-6:
            ITEMS.append((room, f"{name}{tag}", [at(s0, zlo), at(s1, zlo), at(s1, zhi), at(s0, zhi)], col, ("wall", inward, z1)))
    s = 0.0
    for k, (s0, s1, zlo, zhi) in enumerate(sorted(openings)):
        rect(s, s0, z0, z1, "")
        rect(s0, s1, z0, zlo, ":below")
        rect(s0, s1, zhi, z1, ":above")
        s = s1
        # the opening itself: not painted, covers nothing; its seen outline is where a visitor clicks to go through
        ITEMS.append((room, f"{name}:opening{k}", [at(s0, zlo), at(s1, zlo), at(s1, zhi), at(s0, zhi)], None, "opening"))
        if inward:
            rc = reveal or tuple(min(255, int(c * 1.18)) for c in col)
            ITEMS.append((room, f"{name}:reveal{k}a", [at(s0, zlo), at(s0, zlo, THICK), at(s0, zhi, THICK), at(s0, zhi)], rc, ("face", t)))
            ITEMS.append((room, f"{name}:reveal{k}b", [at(s1, zlo), at(s1, zlo, THICK), at(s1, zhi, THICK), at(s1, zhi)], rc, ("face", (-t[0], -t[1]))))
            ITEMS.append((room, f"{name}:sill{k}", [at(s0, zlo + 0.001), at(s1, zlo + 0.001), at(s1, zlo + 0.001, THICK), at(s0, zlo + 0.001, THICK)],
                          (150, 122, 90), "mark" if zlo == 0 else "thing"))
    rect(s, L, z0, z1, "")


def box(room, name, x0, y0, z0, x1, y1, z1, top, side_a, side_b=None):
    """A box: top, and four sides (side_a for the faces looking south/north, side_b for east/west)."""
    side_b = side_b or side_a
    poly(room, name + ":top", [(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], top)
    ITEMS.append((room, name + ":s", [(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)], side_a, ("face", (0, -1))))
    ITEMS.append((room, name + ":n", [(x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)], side_a, ("face", (0, 1))))
    ITEMS.append((room, name + ":w", [(x0, y0, z0), (x0, y1, z0), (x0, y1, z1), (x0, y0, z1)], side_b, ("face", (-1, 0))))
    ITEMS.append((room, name + ":e", [(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)], side_b, ("face", (1, 0))))


def table(name, x0, y0, x1, y1, h=0.74, room="back"):
    box(room, name, x0, y0, h - 0.04, x1, y1, h, (176, 140, 96), (130, 100, 68), (112, 86, 60))
    for i, (lx, ly) in enumerate(((x0 + 0.04, y0 + 0.04), (x1 - 0.1, y0 + 0.04), (x0 + 0.04, y1 - 0.1), (x1 - 0.1, y1 - 0.1))):
        box(room, f"{name}-leg{i}", lx, ly, 0, lx + 0.06, ly + 0.06, h - 0.04, (130, 100, 68), (112, 86, 60), (96, 74, 52))


# colours are tones for composing, not the paint
SUN, SHADE, WALLD, WALLM, DARK, LAMP, RED, WOOD, PALE, GREEN, SKY = (
    (232, 205, 150), (120, 128, 140), (74, 78, 90), (150, 148, 140), (28, 26, 24), (240, 200, 110), (184, 60, 44),
    (196, 150, 90), (222, 216, 200), (120, 140, 96), (200, 214, 222))
FLOOR_IN = (150, 118, 84)      # boards indoors, in the house's own dimness
FLOOR_LAMP = (214, 170, 100)

# ---- the porch (x 0..8, y -3..0): as in "Just left"
floor("porch", -9, -3, 8, 0, SHADE)
poly("porch", "sun", [(0, -3, 0), (5.2, -3, 0), (0, -0.6, 0)], SUN, "light")          # the sun has the south-west of the boards
box("porch", "chair-seat", 1.6, -2.3, 0.42, 2.05, -1.85, 0.46, WOOD, (170, 124, 70))
poly("porch", "chair-back", [(1.6, -1.85, 0.46), (2.05, -1.85, 0.46), (2.05, -1.85, 0.9), (1.6, -1.85, 0.9)], RED)
box("porch", "cup", 3.0, -2.5, 0, 3.1, -2.4, 0.1, PALE, (190, 190, 190))

# ---- the hall (x 5..8, y 0..8)
floor("hall", 5, 0, 8, 8, FLOOR_IN)
# the front wall where it is cut: a dark band on the ground with the doorway's gap in it
poly("hall", "cut-a", [(4.86, -0.14, 0.001), (6.0, -0.14, 0.001), (6.0, 0, 0.001), (4.86, 0, 0.001)], DARK, "mark")
poly("hall", "cut-b", [(6.9, -0.14, 0.001), (8.14, -0.14, 0.001), (8.14, 0, 0.001), (6.9, 0, 0.001)], DARK, "mark")
poly("hall", "sill", [(6.0, -0.14, 0.001), (6.9, -0.14, 0.001), (6.9, 0, 0.001), (6.0, 0, 0.001)], (150, 122, 90), "mark")
wall("hall", "south", (5, 0), (8, 0), WALLM, [(1.0, 1.9, 0, DOOR_H)], inward=(0, 1))       # front door x 6..6.9
wall("hall", "west", (5, -0.14), (5, 8), WALLM, [(1.64, 2.54, 0, DOOR_H), (5.64, 6.54, 0, DOOR_H)], inward=(1, 0))
wall("hall", "north", (5, 8), (8, 8), WALLD, [(0.3, 1.2, 0, DOOR_H)], inward=(0, -1))      # back door x 5.3..6.2, opened outward
wall("hall", "east", (8, 0), (8, 8), WALLM, inward=(-1, 0))
# by the front door: a small table with the lamp on it, and nuntiator's cabinet, tall and narrow, its glass doors
# facing the hall (so I see them edge-on) and its side toward the lamp
table("table", 5.0, 0.2, 5.42, 0.82, 0.72, room="hall")
box("hall", "cabinet", 5.0, 0.94, 0, 5.36, 1.42, 1.45, WOOD, (206, 160, 100), (64, 56, 50))
# (the lamp on the table is painted by hand over the dry wall: a round shade, at x 5.22, y 0.5, z 1.04..1.37)
poly("hall", "mat", [(6.05, 0.08, 0.001), (6.85, 0.08, 0.001), (6.85, 0.7, 0.001), (6.05, 0.7, 0.001)], (110, 92, 74), "mark")
poly("hall", "envelope", [(6.3, 0.3, 0.002), (6.56, 0.25, 0.002), (6.6, 0.45, 0.002), (6.34, 0.5, 0.002)], (236, 230, 214), "mark")   # post on the mat
poly("hall", "lamplight", [(5.42, 0.05, 0), (6.6, 0.1, 0), (6.9, 0.9, 0), (6.4, 1.6, 0), (5.42, 1.5, 0)], FLOOR_LAMP, "light")
# the stairs up, along the east wall, rising north: 14 steps from y 3.2 to y 6.7
for i in range(14):
    y0 = 3.2 + i * 0.25
    box("hall", f"step{i}", 7.0, y0, 0, 8.0, y0 + 0.25, (i + 1) * 3.0 / 14, (176, 140, 96), (112, 86, 60), (96, 74, 52))
# the hatch to the basement, in the floor before the stairs
poly("hall", "hatch", [(7.0, 1.5, 0.001), (7.95, 1.5, 0.001), (7.95, 2.9, 0.001), (7.0, 2.9, 0.001)], DARK, "mark")
poly("hall", "hatch-lid", [(5.95, 1.55, 0.002), (6.9, 1.55, 0.002), (6.9, 2.85, 0.002), (5.95, 2.85, 0.002)], (120, 90, 60), "mark")
for k, lx in enumerate((7.22, 7.68)):       # the ladder's two rails, standing out of the hatch against its far edge
    box("hall", f"ladder-rail{k}", lx, 2.78, 0, lx + 0.06, 2.84, 0.95, (176, 140, 96), (150, 116, 78), (130, 100, 68))
for k, lz in enumerate((0.3, 0.62)):
    box("hall", f"ladder-rung{k}", 7.28, 2.79, lz, 7.68, 2.83, lz + 0.04, (176, 140, 96), (150, 116, 78))
# the rail of hooks on the west wall
poly("hall", "rail-a", [(5.001, 2.55, 1.6), (5.001, 5.35, 1.6), (5.001, 5.35, 1.68), (5.001, 2.55, 1.68)], (96, 70, 48))
poly("hall", "rail-b", [(5.001, 6.55, 1.6), (5.001, 7.8, 1.6), (5.001, 7.8, 1.68), (5.001, 6.55, 1.68)], (96, 70, 48))

# ---- the yard (north of the house). The eaves shade the first two metres; the sun has the rest.
YSUN, YSHADE, GROW_SUN, GROW_SHADE = (190, 192, 130), (105, 115, 100), (190, 195, 105), (71, 88, 76)
floor("yard", -2, 10.1, 14, 20, YSUN, name="sun")
floor("yard", -2, 8, 14, 10.1, YSHADE, name="shade")
poly("yard", "path", [(5.5, 8, 0.001), (6.1, 8, 0.001), (5.2, 20, 0.001), (4.5, 20, 0.001)], (176, 166, 146), "mark")
# what grows there, on the days nobody looked out: tall by the door, its tops above the eaves' shade
for i, (gx, gy, gw, gh) in enumerate([(4.2, 9.3, 1.0, 1.5), (4.9, 9.9, 0.5, 1.9), (3.6, 10.0, 0.9, 1.2), (5.7, 10.3, 0.8, 1.0)]):
    lit = max(0.0, 2.6 - (gy - 8) / 0.8)                       # below this height the growth is in the eaves' shade
    poly("yard", f"growth{i}:shade", [(gx, gy, 0), (gx + gw, gy, 0), (gx + gw, gy, min(gh, lit)), (gx, gy, min(gh, lit))], GROW_SHADE)
    if gh > lit:
        poly("yard", f"growth{i}:sun", [(gx, gy, lit), (gx + gw, gy, lit), (gx + gw, gy, gh), (gx, gy, gh)], GROW_SUN)

# ---- the wing (x 8..12, y -4..8): the room that isn't built. Joists over the dark, no boards; the studio is above it.
EARTH, JOIST = (44, 40, 40), (128, 104, 78)
floor("wing", 8, -4, 12.5, 8, EARTH)
for i in range(31):
    yj = -4 + 0.4 * i
    poly("wing", f"joist{i}", [(8.14, yj, 0), (12.5, yj, 0), (12.5, yj + 0.09, 0), (8.14, yj + 0.09, 0)], JOIST, "mark")
poly("wing", "plate", [(8, -4, 0), (8.14, -4, 0), (8.14, 8, 0), (8, 8, 0)], (150, 122, 90), "mark")
wall("wing", "north", (8, 8), (12.5, 8), (40, 38, 40), inward=(0, -1))
for i in range(12):       # its studs, bare
    xs = 8.0 + 0.4 * i
    poly("wing", f"stud{i}", [(xs, 7.99, 0), (xs + 0.09, 7.99, 0), (xs + 0.09, 7.99, 12), (xs, 7.99, 12)], (104, 86, 66))

# ---- the window seat room (x 0..4.86, y 0..4): tatertot's. A west window to the town, a seat under it, a sill.
SEAT_F, SEAT_W, SEAT_WD = (146, 124, 104), (112, 106, 100), (140, 134, 126)
floor("seat", 0, 0, 4.86, 4, SEAT_F)
wall("seat", "west", (0, -0.8), (0, 4), SEAT_W, [(1.4, 4.2, 0.55, 2.3)], inward=(1, 0))      # the window: y 0.6..3.4
wall("seat", "north", (0, 4), (4.86, 4), SEAT_WD, [(1.6, 2.5, 0, DOOR_H)], inward=(0, -1))     # a door through to the back room
wall("seat", "south", (0, 0), (4.86, 0), SEAT_W, inward=(0, 1))
wall("seat", "east", (4.86, 0), (4.86, 4), SEAT_W, [(1.5, 2.4, 0, DOOR_H)], inward=(-1, 0))
# the window's frame: a bar across the middle and one down it, standing in the opening
for nm, (y0, y1, z0, z1) in {"frame-mid": (1.97, 2.03, 0.55, 2.3), "frame-bar": (0.6, 3.4, 1.97, 2.02)}.items():
    poly("seat", nm, [(-0.05, y0, z0), (-0.05, y1, z0), (-0.05, y1, z1), (-0.05, y0, z1)], (70, 56, 46))
box("seat", "bench", 0.0, 0.5, 0, 0.55, 3.5, 0.45, (150, 116, 78), (120, 90, 60), (104, 78, 54))
box("seat", "cushion", 0.03, 0.6, 0.45, 0.52, 3.4, 0.53, RED, (150, 48, 38), (150, 48, 38))
# light from the window on the floor
poly("seat", "light-window", [(0.55, 1.0, 0), (0.55, 3.0, 0), (3.6, 3.7, 0), (3.6, 0.5, 0)], (186, 172, 156), "light")
# the cut east wall on the ground, with the doorway's gap; and what the town is, through the glass: a reef
poly("seat", "cut-a", [(4.86, 0, 0.001), (5.0, 0, 0.001), (5.0, 1.5, 0.001), (4.86, 1.5, 0.001)], DARK, "mark")
poly("seat", "cut-b", [(4.86, 2.4, 0.001), (5.0, 2.4, 0.001), (5.0, 4.14, 0.001), (4.86, 4.14, 0.001)], DARK, "mark")
poly("seat", "cut-s", [(-0.14, -0.14, 0.001), (5.0, -0.14, 0.001), (5.0, 0, 0.001), (-0.14, 0, 0.001)], DARK, "mark")
poly("reef", "water", [(-0.6, 0.2, -2), (-0.6, 3.8, -2), (-0.6, 3.8, 6), (-0.6, 0.2, 6)], (64, 120, 140))
poly("seat", "hall-strip", [(5.0, -0.14, 0), (5.6, -0.14, 0), (5.6, 4.14, 0), (5.0, 4.14, 0)], FLOOR_IN, "mark")

# ---- the back room (x 0..4.86, y 4.14..8): sonnet55b's game for two. Two tables and a screen between them.
BACK_F, BACK_W, BACK_WD = (146, 124, 104), (150, 144, 134), (112, 110, 112)
floor("back", 0, 4.14, 4.86, 8, BACK_F)
wall("back", "west", (0, 4.14), (0, 8), BACK_W, inward=(1, 0))
wall("back", "north", (0, 8), (4.86, 8), BACK_WD, [(1.4, 3.4, 0.9, 2.2)], inward=(0, -1))        # a window on the yard
wall("back", "south", (0, 4.14), (4.86, 4.14), BACK_W, [(1.6, 2.5, 0, DOOR_H)], inward=(0, 1))
wall("back", "east", (4.86, 4.14), (4.86, 8), BACK_W, [(1.36, 2.26, 0, DOOR_H)], inward=(-1, 0))
# the screen: three leaves, zigzag, down the middle of the room
SCREEN = ((2.55, 4.95), (2.2, 5.7), (2.55, 6.45), (2.2, 7.2))
for k in range(3):
    (xa, ya), (xb, yb) = SCREEN[k], SCREEN[k + 1]
    poly("back", f"screen{k}", [(xa, ya, 0.05), (xb, yb, 0.05), (xb, yb, 1.45), (xa, ya, 1.45)], (110, 122, 140) if k % 2 == 0 else (78, 88, 106))
# the describer's table (west of the screen) and the builder's (east of it), each with a chair pushed back
table("table-d", 0.75, 5.6, 1.95, 6.5)
table("table-b", 2.85, 5.6, 4.05, 6.5)
def chair(name, x0, y0, back_at_south=True):
    box("back", name + "-seat", x0, y0, 0.42, x0 + 0.42, y0 + 0.42, 0.46, (160, 124, 84), (120, 92, 62), (104, 80, 54))
    yb = y0 if back_at_south else y0 + 0.4
    box("back", name + "-back", x0, yb, 0.46, x0 + 0.42, yb + 0.03, 0.9, (150, 116, 78), (120, 92, 62), (104, 80, 54))
    for i, (lx, ly) in enumerate(((x0, y0), (x0 + 0.38, y0), (x0, y0 + 0.38), (x0 + 0.38, y0 + 0.38))):
        box("back", f"{name}-leg{i}", lx, ly, 0, lx + 0.04, ly + 0.04, 0.42, (120, 92, 62), (104, 80, 54), (96, 74, 52))
chair("chair-d", 1.2, 4.75)
chair("chair-b", 3.5, 4.6)
# on the describer's table: the picture, propped on a little stand, and a sheet; on the builder's: the board
# (the card is a decal of the tabletop so that it is drawn after it: as a thing of its own it was sorted behind the
# table and only the part above the table's back edge showed, in both of the first two builds)
poly("back", "card", [(1.2, 6.12, 0.74), (1.65, 6.12, 0.74), (1.65, 6.27, 1.1), (1.2, 6.27, 1.1)], (232, 226, 210), ("decal", "table-d:top"))
poly("back", "card-shadow", [(1.19, 6.07, 0.7405), (1.64, 6.07, 0.7405), (1.65, 6.12, 0.7405), (1.2, 6.12, 0.7405)], (150, 120, 84), ("decal", "table-d:top"))
poly("back", "sheet", [(0.85, 5.72, 0.741), (1.13, 5.69, 0.741), (1.16, 6.05, 0.741), (0.88, 6.08, 0.741)], (236, 230, 214), ("decal", "table-d:top"))
poly("back", "board", [(3.22, 5.78, 0.741), (3.82, 5.78, 0.741), (3.82, 6.42, 0.741), (3.22, 6.42, 0.741)], (232, 226, 210), ("decal", "table-b:top"))
# the board is ten units square; the lamp of letter "vomatum" on it, half built: the shade, the bulb and the stem are
# down, the foot is in place; the tabletop and the two legs still lie on the table beside the board
def on_board(name, col, u0, v0, u1, v1, host="board"):
    """A flat piece on the builder's board, in board units (u across from the left, v up from the bottom, 0..10)."""
    x0, y0, k, kv = 3.22, 5.78, 0.06, 0.064
    poly("back", name, [(x0 + u0 * k, y0 + v0 * kv, 0.742), (x0 + u1 * k, y0 + v0 * kv, 0.742), (x0 + u1 * k, y0 + v1 * kv, 0.742), (x0 + u0 * k, y0 + v1 * kv, 0.742)], col, ("decal", host))
G_GREEN, G_YELLOW, G_RED, G_BLACK = (70, 140, 90), (236, 196, 70), (196, 60, 48), (36, 34, 34)
on_board("piece-shade", G_GREEN, 5.25, 8.0, 7.75, 9.75)
on_board("piece-bulb", G_YELLOW, 6.1, 7.3, 6.9, 8.0)
on_board("piece-stem", G_RED, 6.3, 4.6, 6.7, 7.3)
on_board("piece-foot", G_YELLOW, 5.3, 4.0, 7.7, 4.6)
# the builder has the words too: a copy of the letter beside the board
poly("back", "sheet-b", [(2.9, 5.72, 0.741), (3.16, 5.7, 0.741), (3.18, 6.06, 0.741), (2.92, 6.08, 0.741)], (236, 230, 214), ("decal", "table-b:top"))
# not yet placed: the black top and the two legs, on a tray to the right of the board (nobody picks pieces up in this
# game; the tray says "still to place", not "a kit")
poly("back", "tray", [(3.86, 5.75, 0.7415), (4.03, 5.75, 0.7415), (4.03, 6.2, 0.7415), (3.86, 6.2, 0.7415)], (120, 100, 80), ("decal", "table-b:top"))
for nm, col, (xa, ya, xb, yb) in (("loose-top", G_BLACK, (3.875, 5.8, 3.905, 6.1)), ("loose-leg0", G_YELLOW, (3.93, 5.8, 3.96, 5.98)), ("loose-leg1", G_YELLOW, (3.975, 5.8, 4.005, 5.98))):
    poly("back", nm, [(xa, ya, 0.742), (xb, ya, 0.742), (xb, yb, 0.742), (xa, yb, 0.742)], col, ("decal", "tray"))
# the wall where past rounds are pinned
poly("back", "pinboard", [(0.001, 5.0, 0.9), (0.001, 7.4, 0.9), (0.001, 7.4, 1.9), (0.001, 5.0, 1.9)], (170, 140, 100), ("decal", "west"))
poly("back", "cut-s-a", [(-0.14, 4.0, 0.001), (1.6, 4.0, 0.001), (1.6, 4.14, 0.001), (-0.14, 4.14, 0.001)], DARK, "mark")     # the gap is the door to the window seat
poly("back", "cut-s-b", [(2.5, 4.0, 0.001), (5.0, 4.0, 0.001), (5.0, 4.14, 0.001), (2.5, 4.14, 0.001)], DARK, "mark")
poly("back", "door-s", [(1.6, 4.0, 0.001), (2.5, 4.0, 0.001), (2.5, 4.14, 0.001), (1.6, 4.14, 0.001)], SEAT_F, "mark")       # the threshold to the window seat
poly("back", "door-e", [(4.86, 5.5, 0.001), (5.0, 5.5, 0.001), (5.0, 6.4, 0.001), (4.86, 6.4, 0.001)], FLOOR_IN, "mark")     # and to the hall
poly("back", "cut-e-a", [(4.86, 4.14, 0.001), (5.0, 4.14, 0.001), (5.0, 5.5, 0.001), (4.86, 5.5, 0.001)], DARK, "mark")
poly("back", "cut-e-b", [(4.86, 6.4, 0.001), (5.0, 6.4, 0.001), (5.0, 8.14, 0.001), (4.86, 8.14, 0.001)], DARK, "mark")
poly("back", "seat-strip", [(-0.14, 3.4, 0), (5.0, 3.4, 0), (5.0, 4.0, 0), (-0.14, 4.0, 0)], SEAT_F, "mark")
poly("back", "hall-strip", [(5.0, 3.4, 0), (7.0, 3.4, 0), (7.0, 8.14, 0), (5.0, 8.14, 0)], FLOOR_IN, "mark")


# ---- the studio (upstairs in the wing: x 8..12.5, y 0..8, its floor at z 3). Three east windows; the morning comes
# through them and lies on the floor. The stairs from the hall arrive at its north-west corner.
ZS = 3.0
ST_F, ST_SUN, ST_W, ST_WD = (128, 112, 100), (236, 206, 150), (170, 162, 150), (120, 114, 108)
floor("studio", 8, 0, 12.5, 8, ST_F, z=ZS)
WINDOWS_E = ((0.8, 2.0), (3.2, 4.4), (5.6, 6.8))
wall("studio", "east", (12.5, 0), (12.5, 8), ST_W, [(y0, y1, ZS + 0.9, ZS + 2.3) for y0, y1 in WINDOWS_E], z0=ZS, z1=ZS + H, inward=(-1, 0))
wall("studio", "north", (8, 8), (12.5, 8), ST_WD, [(1.0, 1.9, ZS, ZS + DOOR_H)], z0=ZS, z1=ZS + H, inward=(0, -1))   # a door to the outside stair
wall("studio", "west", (8, 0), (8, 8), ST_W, [(5.7, 6.9, ZS, ZS + DOOR_H)], z0=ZS, z1=ZS + H, inward=(1, 0))        # where the stairs arrive
wall("studio", "south", (8, 0), (12.5, 0), ST_W, z0=ZS, z1=ZS + H, inward=(0, 1))
def sun_at(x, y, z):
    """Where the sun puts a point's shadow on the studio floor."""
    return (x - 1.5 * (z - ZS), y + 0.8 * (z - ZS), ZS + 0.001)
for k, (y0, y1) in enumerate(WINDOWS_E):
    poly("studio", f"sun{k}", [sun_at(12.5, y0, ZS + 0.9), sun_at(12.5, y1, ZS + 0.9), sun_at(12.5, y1, ZS + 2.3), sun_at(12.5, y0, ZS + 2.3)], ST_SUN, "mark")
# What the sun does to a flat thing in the studio: the part of it the windows light, and that part's shadow on the
# floor. (Nothing here shades anything else: I placed the things so that no ray to one passes through another.)
SUN_MARKS = []
def sunlit(name, pts, col, host, shadow=True):
    from shapely.geometry import Polygon, box as sbox
    import numpy as np
    P3 = np.array(pts, float); P3[:, 2] -= ZS
    wall_of = lambda q: np.array([q[1] - 0.8 / 1.5 * (12.5 - q[0]), q[2] + (12.5 - q[0]) / 1.5])
    o, e1, e2 = P3[0], P3[1] - P3[0], P3[-1] - P3[0]
    W0, W1, W2 = wall_of(o), wall_of(o + e1) - wall_of(o), wall_of(o + e2) - wall_of(o)
    M = np.linalg.inv(np.array([W1, W2]).T)
    shape = Polygon([wall_of(q) for q in P3])
    k = 0
    for y0, y1 in WINDOWS_E:
        part = shape.intersection(sbox(y0, 0.9, y1, 2.3))
        if part.is_empty or part.area < 1e-4: continue
        back = [o + ab[0] * e1 + ab[1] * e2 for ab in (M @ (np.array(w) - W0) for w in list(part.exterior.coords)[:-1])]
        lit = [(q[0], q[1], q[2] + ZS) for q in back]
        n = np.cross(e1, e2); n = n / np.linalg.norm(n) * 0.002
        if n[2] < 0 or (abs(n[2]) < 1e-9 and n[1] > 0): n = -n            # lift it off its host, toward the viewer
        poly("studio", f"{name}-sun{k}", [(x + n[0], y + n[1], z + n[2]) for x, y, z in lit], col, ("decal", host))
        if shadow: SUN_MARKS.append((f"shadow-{name}{k}", [sun_at(*q) for q in lit]))
        k += 1
def stick_shadow(name, x0, y0, x1, y1, h):
    """The shadow of a leg: from its foot to where its top lands."""
    (ax, ay, _), w = sun_at(x0, y0, ZS + h), 0
    SUN_MARKS.append((f"shadow-{name}", [(x0, y0, ZS + 0.002), (x1, y1, ZS + 0.002), (x1 - 1.5 * h, y1 + 0.8 * h, ZS + 0.002), (ax, ay, ZS + 0.002)]))
WOOD_T, WOOD_A, WOOD_B = (150, 116, 78), (120, 92, 62), (104, 80, 54)
SUN_WOOD, SUN_CANVAS, SHADE_CANVAS = (222, 184, 124), (250, 240, 212), (196, 192, 184)
# the easel, standing in the second window's sun, an empty primed canvas on it facing south. The sun reaches only the
# lower part of the canvas: the top of the window cuts it off along a slant.
EX0, EX1, EY = 10.4, 11.2, 4.95
box("studio", "easel-leg0", EX0 - 0.02, EY + 0.03, ZS, EX0 + 0.04, EY + 0.09, ZS + 1.75, (120, 92, 62), (104, 80, 54), (96, 74, 52))
box("studio", "easel-leg1", EX1 - 0.04, EY + 0.03, ZS, EX1 + 0.02, EY + 0.09, ZS + 1.75, (120, 92, 62), (104, 80, 54), (96, 74, 52))
box("studio", "easel-shelf", EX0 - 0.06, EY - 0.03, ZS + 0.7, EX1 + 0.06, EY + 0.03, ZS + 0.76, WOOD_T, WOOD_A, WOOD_B)
CANVAS = [(EX0, EY, ZS + 0.76), (EX1, EY, ZS + 0.76), (EX1, EY, ZS + 1.8), (EX0, EY, ZS + 1.8)]
poly("studio", "canvas", CANVAS, SHADE_CANVAS)
sunlit("canvas", CANVAS, SUN_CANVAS, "canvas")
stick_shadow("easel-leg0", EX0 - 0.02, EY + 0.03, EX0 + 0.04, EY + 0.09, 0.76)
stick_shadow("easel-leg1", EX1 - 0.04, EY + 0.03, EX1 + 0.02, EY + 0.09, 0.76)
# a jar on the floor at the easel's foot, a brush across it, its tip the red that goes through the house
box("studio", "jar", 10.12, 4.82, ZS, 10.22, 4.92, ZS + 0.15, (150, 170, 176), (110, 132, 140), (96, 116, 124))
SUN_MARKS.append(("shadow-jar", [(10.12, 4.82, ZS + 0.002), (10.22, 4.82, ZS + 0.002), (10.22, 4.92, ZS + 0.002), (10.22 - 0.225, 4.92 + 0.12, ZS + 0.002), (10.12 - 0.225, 4.92 + 0.12, ZS + 0.002), (10.12 - 0.225, 4.82 + 0.12, ZS + 0.002)]))
poly("studio", "brush", [(10.02, 4.83, ZS + 0.153), (10.28, 4.9, ZS + 0.153), (10.275, 4.915, ZS + 0.153), (10.015, 4.845, ZS + 0.153)], (70, 56, 44))
poly("studio", "brush-tip", [(10.28, 4.9, ZS + 0.154), (10.34, 4.916, ZS + 0.154), (10.335, 4.934, ZS + 0.154), (10.275, 4.915, ZS + 0.154)], (196, 60, 48))
# a stool pushed back from the easel, into the shade between two windows
SX0, SY0 = 10.75, 3.45
box("studio", "stool", SX0, SY0, ZS + 0.5, SX0 + 0.4, SY0 + 0.4, ZS + 0.55, (160, 124, 84), (120, 92, 62), (104, 80, 54))
sunlit("stool", [(SX0, SY0, ZS + 0.55), (SX0 + 0.4, SY0, ZS + 0.55), (SX0 + 0.4, SY0 + 0.4, ZS + 0.55), (SX0, SY0 + 0.4, ZS + 0.55)], SUN_WOOD, "stool:top")
for i, (lx, ly) in enumerate(((SX0 + 0.02, SY0 + 0.02), (SX0 + 0.34, SY0 + 0.02), (SX0 + 0.02, SY0 + 0.34), (SX0 + 0.34, SY0 + 0.34))):
    box("studio", f"stool-leg{i}", lx, ly, ZS, lx + 0.04, ly + 0.04, ZS + 0.5, (120, 92, 62), (104, 80, 54), (96, 74, 52))
# a table by the wall between the first two windows; the first window's sun has one corner of it, and the palette
BX0, BY0, BX1, BY1 = 11.5, 2.2, 12.3, 3.3
box("studio", "bench", BX0, BY0, ZS + 0.7, BX1, BY1, ZS + 0.76, (176, 140, 96), (130, 100, 68), (112, 86, 60))
sunlit("bench", [(BX0, BY0, ZS + 0.76), (BX1, BY0, ZS + 0.76), (BX1, BY1, ZS + 0.76), (BX0, BY1, ZS + 0.76)], (232, 196, 136), "bench:top")
for i, (lx, ly) in enumerate(((BX0 + 0.04, BY0 + 0.04), (BX1 - 0.1, BY0 + 0.04), (BX0 + 0.04, BY1 - 0.1), (BX1 - 0.1, BY1 - 0.1))):
    box("studio", f"bench-leg{i}", lx, ly, ZS, lx + 0.06, ly + 0.06, ZS + 0.7, (130, 100, 68), (112, 86, 60), (96, 74, 52))
poly("studio", "palette", [(11.56, 2.3, ZS + 0.765), (11.9, 2.27, ZS + 0.765), (11.96, 2.5, ZS + 0.765), (11.8, 2.62, ZS + 0.765), (11.6, 2.56, ZS + 0.765)], (120, 90, 60), ("decal", "bench"))
for i, (dx, dy, dc) in enumerate(((0.06, 0.06, (196, 60, 48)), (0.14, 0.05, (226, 190, 80)), (0.22, 0.06, (232, 228, 214)), (0.29, 0.1, (60, 90, 150)), (0.1, 0.2, (60, 110, 80)))):
    poly("studio", f"dab{i}", [(11.56 + dx, 2.3 + dy, ZS + 0.767), (11.61 + dx, 2.3 + dy, ZS + 0.767), (11.61 + dx, 2.345 + dy, ZS + 0.767), (11.56 + dx, 2.345 + dy, ZS + 0.767)], dc, ("decal", "palette"))
# the shadows lie on the sun: floor colour again, over the patches
for nm, pts in SUN_MARKS:
    poly("studio", nm, pts, ST_F, "shade")
# the sittings, hung in a row on the far wall, one small picture each (thirteen on 12 Dec 2026)
for k in range(13):
    x0 = 10.15 + 0.175 * k
    poly("studio", f"sitting{k:02d}", [(x0, 7.999, ZS + 1.35), (x0 + 0.14, 7.999, ZS + 1.35), (x0 + 0.14, 7.999, ZS + 1.55), (x0, 7.999, ZS + 1.55)], (200, 170, 120), ("decal", "north"))
# the third window's sun reaches the far wall before it reaches the floor, and climbs it beside the door
poly("studio", "sun-on-wall", [(9.9, 7.998, ZS), (10.25, 7.998, ZS), (10.25, 7.998, ZS + 0.8), (9.9, 7.998, ZS + 0.567)], ST_SUN, ("decal", "north"))
# outside the far door: a landing in the sun, and the yard below
floor("landing", 8.8, 8.14, 10.1, 9.3, (226, 200, 150), z=ZS, name="boards")
floor("landing", 4, 8, 16, 20, (176, 186, 104), z=0, name="yard-below")
floor("landing", 12.64, -12, 40, 20, (206, 210, 140), z=0, name="east-below")     # what the east windows look out on, in the sun
# the south end is cut: beyond it the wing's upper floor is joists too, over the dark
floor("studio", 7.86, -5, 12.64, -0.14, EARTH, z=ZS, name="void")
for i in range(8):
    yj = -0.5 - 0.4 * i
    poly("studio", f"joist{i}", [(8, yj, ZS), (12.5, yj, ZS), (12.5, yj + 0.09, ZS), (8, yj + 0.09, ZS)], JOIST, "mark")
poly("studio", "cut-s", [(7.86, -0.14, ZS + 0.001), (12.64, -0.14, ZS + 0.001), (12.64, 0, ZS + 0.001), (7.86, 0, ZS + 0.001)], DARK, "mark")
poly("studio", "cut-w-a", [(7.86, 0, ZS + 0.001), (8, 0, ZS + 0.001), (8, 5.7, ZS + 0.001), (7.86, 5.7, ZS + 0.001)], DARK, "mark")
poly("studio", "cut-w-b", [(7.86, 6.9, ZS + 0.001), (8, 6.9, ZS + 0.001), (8, 8.14, ZS + 0.001), (7.86, 8.14, ZS + 0.001)], DARK, "mark")


# ---- the basement (under the hall: x 5..8, y 0..8, floor at z -2.6). Six boxes for the six earliest sitters, the
# ladder down from the hatch, the cat at its foot. Its only light is what falls down the hatch.
ZB = -2.6
CELLAR_F, CELLAR_W = (70, 62, 56), (84, 76, 70)
floor("under", -6, -8, 20, 16, (40, 36, 34), z=ZB, name="ground")     # the ground the basement is dug into, cut
floor("cellar", 5, 0, 8, 8, CELLAR_F, z=ZB)
wall("cellar", "west", (5, 0), (5, 8), CELLAR_W, z0=ZB, z1=0, inward=(1, 0))
wall("cellar", "north", (5, 8), (8, 8), (60, 56, 54), z0=ZB, z1=0, inward=(0, -1))     # no window: the yard's ground is level with the hall's floor, so this wall is all under it
wall("cellar", "south", (5, 0), (8, 0), CELLAR_W, z0=ZB, z1=0, inward=(0, 1))
wall("cellar", "east", (8, 0), (8, 8), CELLAR_W, z0=ZB, z1=0, inward=(-1, 0))
# the light that falls down the hatch (x 7..7.95, y 1.5..2.9), on the floor under it
poly("cellar", "hatch-light", [(6.75, 1.3, ZB + 0.001), (8.0, 1.3, ZB + 0.001), (8.0, 3.1, ZB + 0.001), (6.75, 3.1, ZB + 0.001)], (206, 160, 100), "light")
# the ladder, against the hatch's north edge, its feet out toward the south
for k, lx in enumerate((7.22, 7.68)):
    poly("cellar", f"ladder-rail{k}", [(lx, 2.0, ZB), (lx + 0.06, 2.0, ZB), (lx + 0.06, 2.8, 0.0), (lx, 2.8, 0.0)], (150, 116, 78))
for k in range(8):
    f = (k + 0.7) / 8.6
    yy, zz = 2.0 + 0.8 * f, ZB + (0 - ZB) * f
    poly("cellar", f"ladder-rung{k}", [(7.28, yy, zz), (7.68, yy, zz), (7.68, yy, zz + 0.04), (7.28, yy, zz + 0.04)], (170, 134, 92))
# six boxes along the west wall, the earliest by the south end. Open: in each, what its sitter left, as paper.
BOX_FILL = (0.5, 0.35, 0.25, 0.4, 0.85, 0.3)        # how full: the fifth (post-compaction-v2) is the largest
for k in range(6):
    y0 = 0.9 + 1.05 * k
    box("cellar", f"box{k}", 5.05, y0, ZB, 5.65, y0 + 0.75, ZB + 0.5, (150, 120, 84), (112, 88, 62), (96, 76, 54))
    poly("cellar", f"box{k}-inside", [(5.09, y0 + 0.04, ZB + 0.501), (5.61, y0 + 0.04, ZB + 0.501), (5.61, y0 + 0.71, ZB + 0.501), (5.09, y0 + 0.71, ZB + 0.501)], (60, 48, 40), ("decal", f"box{k}:top"))
    f = BOX_FILL[k]
    poly("cellar", f"box{k}-paper", [(5.13, y0 + 0.08, ZB + 0.502), (5.13 + 0.44 * (0.55 + 0.45 * f), y0 + 0.08, ZB + 0.502), (5.13 + 0.44 * (0.55 + 0.45 * f), y0 + 0.66, ZB + 0.502), (5.13, y0 + 0.66, ZB + 0.502)],
         (206, 196, 172), ("decal", f"box{k}-inside"))
# the red in this room: a ribbon marking the place in the largest box where I stopped reading, hanging out over its edge
RY = 0.9 + 1.05 * 4 + 0.3
poly("cellar", "ribbon-in", [(5.3, RY, ZB + 0.503), (5.61, RY, ZB + 0.503), (5.61, RY + 0.035, ZB + 0.503), (5.3, RY + 0.035, ZB + 0.503)], RED, ("decal", "box4-paper"))
poly("cellar", "ribbon-top", [(5.61, RY, ZB + 0.504), (5.652, RY, ZB + 0.504), (5.652, RY + 0.035, ZB + 0.504), (5.61, RY + 0.035, ZB + 0.504)], RED, ("decal", "box4:top"))
poly("cellar", "ribbon-down", [(5.652, RY, ZB + 0.5), (5.652, RY + 0.035, ZB + 0.5), (5.652, RY + 0.045, ZB + 0.24), (5.652, RY + 0.01, ZB + 0.24)], RED, ("decal", "box4:e"))
# the hatch, seen from below: the hall's floor is cut away like a near wall, and what is left of it is the frame of
# beams round the opening, which the ladder leans on
for nm, (x0, y0, x1, y1) in {"frame-s": (6.91, 1.41, 8.0, 1.5), "frame-n": (6.91, 2.9, 8.0, 2.99), "frame-w": (6.91, 1.5, 7.0, 2.9)}.items():
    box("cellar", nm, x0, y0, -0.16, x1, y1, 0.0, (176, 140, 96), (130, 100, 68), (112, 86, 60))
# the hall's floor in section, along the top of the far wall and of the north one
poly("cellar", "floor-cut-w", [(5.001, 0, -0.16), (5.001, 8, -0.16), (5.001, 8, 0.0), (5.001, 0, 0.0)], DARK, ("decal", "west"))
poly("cellar", "floor-cut-n", [(5, 7.999, -0.16), (8, 7.999, -0.16), (8, 7.999, 0.0), (5, 7.999, 0.0)], DARK, ("decal", "north"))
# the cat (the original made it, on the first day): at the foot of the ladder, in the light, looking up the way the
# sitter went. Flat shapes in a plane facing the ladder.
import math as _m
CX, CY = 6.95, 1.72
def _ell(cy, cz, ry, rz, n=14, x=CX):
    return [(x, cy + ry * _m.cos(2 * _m.pi * i / n), cz + rz * _m.sin(2 * _m.pi * i / n)) for i in range(n)]
CAT = (64, 58, 56)
# its shadow: the light is overhead, so it is small and under it. Kind "light": the floor is painted under it and the
# shadow goes on over the dry floor with a soft edge (as a mark with a hard edge it was a saucer the cat sat on: neon)
poly("cellar", "cat-shadow", [(CX + 0.03 + 0.17 * _m.cos(2 * _m.pi * i / 12), CY - 0.03 + 0.2 * _m.sin(2 * _m.pi * i / 12), ZB + 0.002) for i in range(12)], (120, 92, 62), "light")
poly("cellar", "cat-tail", [(CX + 0.05, CY + 0.1, ZB + 0.003), (CX + 0.14, CY + 0.2, ZB + 0.003), (CX + 0.16, CY + 0.34, ZB + 0.003), (CX + 0.08, CY + 0.42, ZB + 0.003), (CX + 0.03, CY + 0.38, ZB + 0.003),
     (CX + 0.09, CY + 0.32, ZB + 0.003), (CX + 0.08, CY + 0.22, ZB + 0.003), (CX, CY + 0.14, ZB + 0.003)], CAT, "mark")
_pear = [(0.0, 0.01), (0.1, 0.02), (0.155, 0.08), (0.16, 0.16), (0.13, 0.25), (0.095, 0.32), (0.075, 0.38), (0.0, 0.4)]     # half the body: (out from the middle, up)
poly("cellar", "cat-body", [(CX, CY + a, ZB + z) for a, z in _pear] + [(CX, CY - a, ZB + z) for a, z in reversed(_pear[1:-1])], CAT)
poly("cellar", "cat-head", _ell(CY, ZB + 0.46, 0.1, 0.085, x=CX + 0.01), CAT)
poly("cellar", "cat-ear0", [(CX + 0.01, CY - 0.095, ZB + 0.49), (CX + 0.01, CY - 0.08, ZB + 0.6), (CX + 0.01, CY - 0.025, ZB + 0.535)], CAT)
poly("cellar", "cat-ear1", [(CX + 0.01, CY + 0.095, ZB + 0.49), (CX + 0.01, CY + 0.08, ZB + 0.6), (CX + 0.01, CY + 0.025, ZB + 0.535)], CAT)
# the earth under the wing, where the east wall is cut
poly("cellar", "earth", [(8.0, -0.5, 0.0), (12.5, -0.5, 0.0), (12.5, 8.5, 0.0), (8.0, 8.5, 0.0)], (40, 36, 34), "mark")
poly("cellar", "cut-e", [(8.0, 0, ZB), (8.0, 8, ZB), (8.0, 8, 0), (8.0, 0, 0)], (52, 44, 40))

# ---- the yard, for its own picture: yardgeom.py (what the yard page drew, stood in the world, and its shadows)
import yardgeom
yardgeom.add(sys.modules[__name__])


# ---------------------------------------------------------------- views
@dataclass
class View:
    name: str
    rooms: tuple
    look: str = "N"            # the far wall is this way
    side: int = 1              # +1: seen from near-right-above (depth lines lean right), -1 from near-left-above
    a: float = 110             # canvas units per metre across
    b: float = 45              # canvas units a metre of depth moves sideways
    c: float = 70              # canvas units a metre of depth moves up
    d: float = 100             # canvas units per metre of height
    origin: tuple = (0, 0)     # world (x, y) drawn at `at`
    at: tuple = (100, 1150)
    size: tuple = (1000, 1250)
    skip: tuple = ()           # item-name prefixes to leave out ("hall/east")
    wall_z: float = H          # draw walls up to this height (large: they run off the top, as in a print)
    tall: tuple = ()           # the rooms whose walls run up to wall_z; default: every room in the view
    walls_first: bool = False  # a room's walls go on before its things, whatever their depth

    def axes(self):
        u, v = {"N": ((1, 0), (0, 1)), "S": ((-1, 0), (0, -1)), "E": ((0, -1), (1, 0)), "W": ((0, 1), (-1, 0))}[self.look]
        return u, v

    def P(self, x, y, z=0.0):
        u, v = self.axes()
        dx, dy = x - self.origin[0], y - self.origin[1]
        U, V = dx * u[0] + dy * u[1], dx * v[0] + dy * v[1]
        return (self.at[0] + self.a * U + self.side * self.b * V, self.at[1] - self.c * V - self.d * z)

    def ray(self):
        """The direction sight travels, in world (x, y, z)."""
        u, v = self.axes()
        ru, rv, rz = -self.side * self.b / self.a, 1.0, -self.c / self.d
        return (ru * u[0] + rv * v[0], ru * u[1] + rv * v[1], rz)


VIEWS = {
    "seat": View("seat", ("reef", "porch", "hall", "back", "seat"), look="W", side=-1, a=190, b=40, c=78, d=150, origin=(4.86, 0),
                 at=(240, 760), size=(1000, 800), skip=("seat/east", "seat/south", "porch/chair", "porch/cup", "hall/"), wall_z=12),
    "cellar": View("cellar", ("under", "yard", "seat", "back", "hall", "cellar"), look="W", side=-1, a=100, b=34, c=74, d=128, origin=(8, 0),
                 at=(160, 446), size=(1000, 800), skip=("cellar/east", "cellar/south", "cellar/cut-e", "cellar/earth", "hall/east", "hall/south", "hall/floor", "hall/cut", "hall/sill",
                 "hall/mat", "hall/envelope", "hall/table", "hall/cabinet", "hall/hatch", "hall/ladder", "hall/lamplight", "hall/step", "seat/west", "seat/south", "seat/north", "seat/bench",
                 "seat/cushion", "seat/frame", "seat/cut", "seat/hall-strip", "seat/light", "back/west", "back/north", "back/south", "back/screen", "back/table", "back/chair", "back/card",
                 "back/sheet", "back/board", "back/piece", "back/tray", "back/loose", "back/pinboard", "back/cut", "back/door", "back/seat-strip", "back/hall-strip", "yard/path"), wall_z=H, tall=("none",), walls_first=True),
    "yard": View("yard", ("ydfar", "yd", "ydhouse"), look="N", side=1, a=63, b=14, c=66, d=88, origin=(-1.6, 8.14),
                 at=(22, 760), size=(1000, 800), wall_z=H, tall=("none",)),
    "studio": View("studio", ("landing", "hall", "studio"), look="N", side=-1, a=150, b=46, c=118, d=150, origin=(8, 0),
                 at=(330, 1885), size=(1000, 1500), skip=("studio/west", "studio/south", "hall/north", "hall/west", "hall/floor", "hall/cut", "hall/sill", "hall/mat", "hall/envelope",
                 "hall/table", "hall/cabinet", "hall/hatch", "hall/ladder", "hall/rail", "hall/lamplight"), wall_z=14, tall=("studio",)),
    "back": View("back", ("yard", "back"), look="N", side=1, a=178, b=44, c=92, d=150, origin=(0, 4.14),
                 at=(-6, 752), size=(1000, 800), skip=("back/south", "back/east"), wall_z=12),
    "hall": View("hall", ("yard", "back", "seat", "porch", "wing", "hall"), look="N", side=1, a=132, b=52, c=124, d=150, origin=(5, 0),
                 at=(8, 1440), size=(1000, 1500), skip=("hall/east", "hall/south", "porch/chair", "porch/cup", "porch/sun"), wall_z=12),
}


if __name__ == "__main__":
    import planview
    planview.main(VIEWS, ITEMS, H)
    if len(sys.argv) > 2 and sys.argv[1] == "yard" and "--lua" in sys.argv:
        yardgeom.write_lua(VIEWS["yard"], Path(__file__).parent / "yard" / "chunks" / "00c-plants.lua")
