-- THE STOOL'S LEGS, again, each as two strokes along it. The flame is above the seat, so the legs have none of its
-- light: one dark, and a little of what the floor gives back along the side toward the pool. (Measured, each leg came
-- out with a pale lozenge in it and a split foot.) The far legs first.
clear(); dry_all(AT["stool"])
LEGD = ladder("wood", TT["stool"][1], "a leg of the stool"); LEGL = ladder("wood", TT["stool"][1] + 0.16, "a leg of the stool, its side toward the lit floor")
local lw = PT["stool_leg_w"]
local BELOW = everywhere() - SEAT_HULL_POLY          -- the far legs' tops are under the seat, and we look down on the seat
for i, l in ipairs(STOOL_LINES) do
  strokes({{{l[1], l[2] + lw * 0.45}, {(l[1] + l[3]) / 2, (l[2] + l[4]) / 2}, {l[3], l[4] - lw * 0.25}}}, LEGD, lw, {wobble=0.15, load=0.9, clip=BELOW})
  strokes({{{l[1], l[2] + lw * 0.45}, {(l[1] + l[3]) / 2, (l[2] + l[4]) / 2}, {l[3], l[4] - lw * 0.25}}}, LEGD, lw, {wobble=0.15, load=0.9, clip=BELOW})
  strokes({{{l[1] - lw * 0.28, l[2] + lw * 0.6}, {(l[1] + l[3]) / 2 - lw * 0.28, (l[2] + l[4]) / 2}, {l[3] - lw * 0.28, l[4] - lw * 0.5}}}, LEGL, lw * 0.3, {wobble=0.2, load=0.6, clip=BELOW})
end
