-- The sun. On the floor it is not yellow: it is the lightest, warmest grey in the picture, and its edges are soft,
-- with a brownish fringe where it gives way to the grey. The window's bars lie in it as soft cool bars that fan from
-- its tip. In the air it is a slanting veil with darker gaps, crossing the door.
local days = 0
while (drying(800, 1000) ~= "dry" or drying(750, 500) ~= "dry") and days < 400 do wait(2 * 24 * 60); days = days + 2 end
palette{scrape={FRAME_S, BROWN, BLUEBLK, LINE_D}}
VEIL  = pile{{"lead white", 8}, {"cobalt blue", 0.1}, {"bone black", 0.2}, medium=0.6}
FRINGE = pile{{"raw umber", 1.5}, {"burnt sienna", 0.5}, {"lead white", 1.5}, medium=0.7}
BAR   = pile{{"lead white", 5}, {"bone black", 0.9}, {"cobalt blue", 0.12}}
local tip, ur, lr = {601, 936}, {1000, 951}, {1000, 1109}
-- in the air first, so the patch lies over its foot: four veils parallel to the beam's upper edge
local function along(t0, t1)                           -- a strip of the beam between two fractions of its width
  local a0, a1 = {531 + 9 * t0, 180 + 430 * t0}, {531 + 9 * t1, 180 + 430 * t1}                -- on the window's right edge
  local b0, b1 = {ur[1] + (tip[1] - ur[1]) * t0, 790 + (936 - 790) * t0 ^ 0.8}, {ur[1] + (tip[1] - ur[1]) * t1, 790 + (936 - 790) * t1 ^ 0.8}
  return (poly({a0, b0, b1, a1}) * rect(0, 0, 1000, FLOORY - 4)):soften(11)
end
for i, s in ipairs{{0.02, 0.2}, {0.27, 0.45}, {0.52, 0.7}, {0.77, 0.97}} do
  work(along(s[1], s[2]), {hand="glaze", pile=VEIL, coverage=1, angle=math.atan(1.3), length={80, 200}, seed=30 + i})
end
-- the patch
patchm = poly({tip, ur, lr})
work(patchm:soften(5), {hand="body", tool="filbert 9", pile=SUN, coverage=2.4, angle=0.2, length={25, 70}, mix_jitter=0.04, fill=true, edge="soft"})
-- the bars in it, fanning from near the tip, wider as they go; and one across
local bb = brush{kind="filbert", width=9, lay=1.2}
local function fan(yr, w)
  bb:reload(BAR, 0.6)
  bb:gesture({{tip[1] + 60, tip[2] + (yr - tip[2]) * 0.15 + 2, 0.1}, {tip[1] + 200, tip[2] + (yr - tip[2]) * 0.5, 0.3 * w}, {1000, yr, 0.6 * w}}, {wobble=1})
end
fan(992, 1.0); fan(1043, 1.2)
bb:reload(BAR, 0.5); bb:gesture({{820, 944, 0.25}, {826, 985, 0.4}, {835, 1040, 0.35}}, {wobble=1})
-- its edges: lost into the floor, and the warm fringe
lose(patchm, {pile=BAR, where=0.6, reach={7, 6}, load=0.2, tool="filbert 6", seed=5})
local fr = brush{kind="filbert", width=12}
fr:reload(FRINGE, 0.25); fr:gesture({{tip[1] - 12, tip[2] + 4, 0.15}, {760, 1010, 0.3}, {1000, 1122, 0.3}}, {wobble=2})
fr:reload(FRINGE, 0.2); fr:gesture({{tip[1] - 6, tip[2] - 7, 0.15}, {800, 934, 0.25}, {1000, 940, 0.25}}, {wobble=2})
