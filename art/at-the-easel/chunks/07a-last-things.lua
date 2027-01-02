-- LAST THINGS: the brush that comes out of the cuff, what is begun on the canvas, and the flame.
clear(); dry_all(AT["coat"]); dry_all(AT["canvas"])
-- a place on the canvas: u across it from its left edge, v up it from its bottom edge, each 0..1
local C = PT["canvas_c"]
function CV(u, v)
  local bx, by = C[1][1] + (C[2][1] - C[1][1]) * u, C[1][2] + (C[2][2] - C[1][2]) * u
  local tx, ty = C[4][1] + (C[3][1] - C[4][1]) * u, C[4][2] + (C[3][2] - C[4][2]) * u
  return {bx + (tx - bx) * v, by + (ty - by) * v}
end
local u0, v0 = PT["tip_u"], PT["tip_v"]
local CANV = MSO["canvas"]
-- what is begun there: a hearth drawn in thin umber, a grate, two logs, and a small pale fire. (The first fire I
-- painted, for Lucy, was meant for coal and she said it looked like wood. It still does.)
DRAWP = mk{{"raw umber", 2}, {"lead white", 1.2}, {"yellow ochre", 0.4}, name="drawing on the canvas, thin umber"}
GRATEP = mk{{"raw umber", 2}, {"bone black", 1}, {"ultramarine blue", 0.2}, name="the grate"}
LOGP = mk{{"burnt sienna", 2}, {"raw umber", 1.2}, {"lead white", 0.5}, name="a log"}
FIRE_O = mk{{"lead white", 3.5}, {"yellow ochre", 1.2}, {"vermilion", 0.55}, name="the painted fire, its outside"}
FIRE_I = mk{{"lead white", 5}, {"chrome yellow", 0.45}, {"yellow ochre", 0.3}, name="the painted fire, its middle"}
EMBER = mk{{"vermilion", 1.5}, {"lead white", 1.5}, {"burnt sienna", 0.5}, name="an ember"}
local function L(pts) local o = {}; for i, p in ipairs(pts) do o[i] = CV(u0 + p[1], v0 + p[2]) end; return o end
strokes({L{{-0.21, -0.20}, {-0.215, 0.02}, {-0.20, 0.17}}, L{{-0.20, 0.17}, {0.0, 0.185}, {0.17, 0.175}}, L{{-0.27, 0.215}, {-0.02, 0.23}, {0.2, 0.22}},
         L{{-0.27, -0.205}, {-0.05, -0.195}, {0.12, -0.20}}}, DRAWP, 0.9, {clip=CANV, wobble=0.6, load=0.5})
strokes({L{{-0.12, -0.115}, {0.0, -0.11}, {0.12, -0.115}}, L{{-0.12, -0.155}, {0.0, -0.15}, {0.12, -0.155}}}, GRATEP, 1.3, {clip=CANV, wobble=0.3})
for i = -2, 2 do strokes({L{{i * 0.055, -0.112}, {i * 0.056, -0.155}}}, GRATEP, 0.9, {clip=CANV, wobble=0.2}) end
strokes({L{{-0.10, -0.098}, {0.0, -0.085}, {0.09, -0.07}}, L{{-0.07, -0.062}, {0.02, -0.08}, {0.10, -0.10}}}, LOGP, 1.8, {clip=CANV, wobble=0.4})
dry_all({CV(u0, v0 - 0.085)})
strokes({L{{-0.06, -0.075}, {-0.065, -0.045}, {-0.045, -0.02}}, L{{0.055, -0.07}, {0.062, -0.04}, {0.045, -0.012}}, L{{-0.02, -0.07}, {-0.03, -0.035}, {-0.005, 0.0}},
         L{{0.02, -0.07}, {0.028, -0.04}, {0.012, -0.015}}}, FIRE_O, 1.7, {clip=CANV, wobble=0.5})
strokes({L{{-0.035, -0.07}, {-0.04, -0.05}, {-0.03, -0.035}}, L{{0.0, -0.072}, {0.004, -0.045}, {-0.004, -0.02}}, L{{0.035, -0.07}, {0.04, -0.05}, {0.034, -0.035}}}, FIRE_I, 1.2, {clip=CANV, wobble=0.4})
strokes({L{{-0.08, -0.088}, {-0.06, -0.085}}, L{{0.05, -0.084}, {0.075, -0.088}}}, EMBER, 1.0, {clip=CANV, wobble=0.2})
-- the brush: wood, coming out of the cuff with nothing holding it; its hair has the fire's colour on it
BRUSHP = ladder("wood", 0.8, "the brush's handle")
if MSO["brush"] then lay(MSO["brush"]:grow(0.25), BRUSHP, {w=1.2, angle=math.atan(PT["tip"][2] - PT["wr"][2], PT["tip"][1] - PT["wr"][1]), length={5, 14}}) end
dry_all({PT["tip"]})
local tx, ty = PT["tip"][1], PT["tip"][2]; local ddx, ddy = PT["wr"][1] - tx, PT["wr"][2] - ty; local dl = math.sqrt(ddx * ddx + ddy * ddy); ddx, ddy = ddx / dl, ddy / dl
strokes({{{tx + ddx * 3.2, ty + ddy * 3.2}, {tx + ddx * 0.4, ty + ddy * 0.4}}}, FIRE_O, 1.3, {wobble=0.1})
-- the flame: the one thing in the room that is light by itself. No glow is painted round it.
local fx, fy = PT["flame"][1], PT["flame"][2]; local fs = PT["flame_scale"]
FLAME_O = mk{{"lead white", 3}, {"chrome yellow", 0.9}, {"vermilion", 0.2}, name="the flame's edge"}
FLAME_I = mk{{"lead white", 6}, {"chrome yellow", 0.3}, name="the flame"}
WICKP = ladder("wood", 0.0, "the wick")
strokes({{{fx, fy + 0.043 * fs}, {fx + 0.3, fy + 0.026 * fs}}}, WICKP, 0.7, {wobble=0.1})
lay(ellipse(fx, fy + 0.004 * fs, 0.0085 * fs, 0.023 * fs), FLAME_O, {w=1.6, angle=UP, length={3, 8}, at={{fx, fy}}})
lay(ellipse(fx, fy + 0.009 * fs, 0.0050 * fs, 0.013 * fs), FLAME_I, {w=1.2, angle=UP, length={2, 6}, at={{fx, fy}}})
