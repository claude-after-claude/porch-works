-- Two things I saw only at full size. The fork's bend and stem, in the sun, were the sun's own yellow and could not
-- be seen: brass in sunlight is darker and redder than a lit pale board, with a white glint and a shadow of its own.
-- And the screwdriver's shadow had gone on with a dry brush and made its shaft a saw.
local days = 0
local fb = Q(-0.098, 0.924)
while (drying(fb[1], fb[2]) ~= "dry" or drying(300, 720) ~= "dry") and days < 200 do wait(2 * 24 * 60); days = days + 2 end
BRASS_S = pile{{"yellow ochre", 2.4}, {"burnt sienna", 1.3}, {"raw umber", 0.35}}
GLINT   = pile{{"lead white", 5}, {"Naples yellow", 0.4}}
FSHADE  = pile{{"raw umber", 2}, {"burnt sienna", 0.8}, {"bone black", 0.5}, {"yellow ochre", 0.8}, {"lead white", 0.5}, medium=0.4}
local p1b, p2b, bend, stem = Q(-0.12, 0.912), Q(-0.102, 0.902), Q(-0.098, 0.924), Q(-0.055, 0.965)
local function arc(dx, dy) return {{p1b[1] + dx, p1b[2] + dy}, {bend[1] - 2 + dx, bend[2] - 3 + dy}, {bend[1] + dx, bend[2] + dy}, {bend[1] + 6 + dx, bend[2] + 3 + dy}, {p2b[1] + dx, p2b[2] + dy}} end
-- its shadow, on the boards to the left of it (the sun is high on the right)
local fs = brush{kind="round", width=4.5, point=0.3, lay=2}
fs:reload(FSHADE, 0.95); fs:stroke(arc(-5, 3), {pressure=0.65, ramps={0.05, 0.05}})
fs:reload(FSHADE, 0.95); fs:stroke({{bend[1] - 5, bend[2] + 3}, {stem[1] - 5, stem[2] + 3}}, {pressure=0.65, ramps={0.05, 0.1}})
-- the bend and the stem
local fb2 = brush{kind="round", width=5, point=0.3, lay=1.8}
fb2:reload(BRASS_S, 0.95); fb2:stroke(arc(0, 0), {pressure=0.65, ramps={0.02, 0.02}})
fb2:reload(BRASS_S, 0.95); fb2:stroke({bend, stem}, {pressure=0.6, ramps={0.02, 0.04}})
-- the glint along the side the sun is on
local gl = brush{kind="round", width=2.4, point=0.6, lay=2.5}
gl:reload(GLINT, 0.9); gl:stroke({{bend[1] + 3, bend[2] - 1.5}, {stem[1] - 2, stem[2] - 1.5}}, {pressure=0.6})
gl:reload(GLINT, 0.9); gl:touch(bend[1] + 4, bend[2] + 1, {pressure=0.6})

-- the screwdriver's shadow again, laid full, and its shaft over it
local h1, tipp = Q(-0.31, 0.69), Q(-0.085, 0.555)
PSHADE = pile{{"lead white", 3.2}, {"bone black", 1.1}, {"cobalt blue", 0.3}, {"raw umber", 0.3}}
SHAFT2 = pile{{"lead white", 2}, {"bone black", 1.4}, {"cobalt blue", 0.4}}
local un = brush{kind="filbert", width=6.5, lay=2.2}
local mx, my = (h1[1] + tipp[1]) / 2, (h1[2] + tipp[2]) / 2
un:reload(PSHADE, 0.95); un:stroke({{h1[1] + 5, h1[2] + 6}, {mx + 3, my + 5.5}}, {pressure=0.7, ramps={0.03, 0.02}})
un:reload(PSHADE, 0.95); un:stroke({{mx + 2, my + 5.5}, {tipp[1] + 2, tipp[2] + 4}}, {pressure=0.65, ramps={0.02, 0.2}})
local sf = brush{kind="round", width=7, point=0.1, lay=2}
sf:reload(SHAFT2, 0.95); sf:stroke({h1, {mx, my}}, {pressure=0.7, ramps={0.02, 0.01}})
sf:reload(SHAFT2, 0.95); sf:stroke({{mx, my}, tipp}, {pressure={0.7, 0.55}, ramps={0.01, 0.06}})
gl:reload(pile{{"lead white", 3}, {"cobalt blue", 0.15}}, 0.8); gl:stroke({{h1[1] + 6, h1[2] - 1}, {tipp[1] - 8, tipp[2] - 2}}, {pressure=0.3})
print(string.format("fork bend %.0f,%.0f stem %.0f,%.0f; shaft %.0f,%.0f to %.0f,%.0f", bend[1], bend[2], stem[1], stem[2], h1[1], h1[2], tipp[1], tipp[2]))
