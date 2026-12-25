-- Five days on. Two things, then stop. The near wall is too light and too blue for a wall at dusk: a thin
-- dark glaze over it, heaviest away from the window, joins it to the ceiling's dark. And the window's
-- light should touch more than the floor: a warm edge on each post and on the rail, on the side that
-- faces the window. Last, the pebble.
wait(5 * 24 * 60)
print(drying(660, 600), drying(120, 400), drying(520, 650))
local away = function(x, y) return clamp((x - 700) / 220, 0, 1) * (1 - clamp(GLOW:at(x, y) * 1.25, 0, 1)) end
wall_glaze = pile{{"bone black", 2}, {"raw umber", 1.2}, {"ultramarine blue", 0.9}, medium=0.9, name="wall_glaze"}
work(WALL:times(away), {hand="glaze", pile=wall_glaze, angle=function(x, y) return math.atan(y - VPY, x - VPX) end,
     coverage=1.5, load_at=away, hug=false, clip=WALL})

warm = pile{{"yellow ochre", 2}, {"orange chrome", 1.2}, {"Naples yellow", 1}, {"lead white", 0.6}, medium=0.2, name="warm"}
local fine = brush{kind="round", width=7, point=0.8}
local function w(pts, wob) fine:load(warm, 0.9); fine:gesture(pts, {wobble=wob or 2}) end
w({{141, 300, 0.25}, {139, 480, 0.5}, {137, 640, 0.5}, {136, 736, 0.3}})            -- the middle post
w({{236, 360, 0.2}, {236, 450, 0.35}, {235, 512, 0.3}})                             -- the far corner post
w({{52, 420, 0.3}, {50, 640, 0.6}, {47, 860, 0.5}}, 3)                              -- the near post, cut by the frame
w({{222, 517, 0.2}, {160, 571, 0.35}, {122, 605, 0.35}})                            -- the rail
w({{118, 607, 0.4}, {60, 656, 0.55}, {4, 704, 0.5}}, 3)
w({{386, 564, 0.3}, {440, 563, 0.4}})                                               -- the far end of the seat

stone = pile{{"lead white", 3}, {"raw umber", 0.3}, {"cobalt blue", 0.15}, name="stone"}
local dab = brush("round", 12)
dab:load(stone, 1.0); dab:touch(505, 652, {pressure=0.7, drag={1, 0.3}})
dab:load(stone, 0.8); dab:touch(511, 655, {pressure=0.55, drag={1, 0.3}})
