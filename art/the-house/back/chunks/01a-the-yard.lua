-- THROUGH THE WINDOW: the yard again, from this side: the eaves' shade, the sun beyond it, and what has grown.
YSHADE = pile{{"lead white", 2.2}, {"viridian", 0.9}, {"raw umber", 0.7}, {"yellow ochre", 0.8}, {"bone black", 0.35}, name="yard, in the eaves' shade"}
YSUN = pile{{"lead white", 7}, {"yellow ochre", 1.0}, {"viridian", 0.4}, {"Naples yellow", 0.6}, name="yard, in the sun"}
GSHADE = pile{{"viridian", 1.4}, {"raw umber", 0.7}, {"yellow ochre", 0.7}, {"bone black", 0.6}, {"lead white", 0.8}, name="growth, in shade"}
GSHADE2 = pile{{"viridian", 1.8}, {"yellow ochre", 0.9}, {"bone black", 0.7}, {"lead white", 0.6}, name="growth, in shade, greener"}
GSUN = pile{{"lead white", 8}, {"chrome yellow", 0.35}, {"viridian", 0.4}, {"yellow ochre", 0.5}, name="growth, its tops in the sun"}
GSUN2 = pile{{"lead white", 5}, {"chrome yellow", 0.3}, {"viridian", 0.5}, {"yellow ochre", 0.6}, name="growth in the sun, deeper"}
yardm = G("yard/*")
local sunline = P(2, 10.1, 0)[2]
local ground_sun = yardm * above(function(x) return sunline end)
lay(yardm - ground_sun, YSHADE, {passes=2, w=6, at={GAT["yard/shade"]}})
lay(ground_sun, YSUN, {passes=2, w=6, at={GAT["yard/sun"]}})
local seed = 11
local function rnd() seed = (seed * 1103515245 + 12345) % 2147483648; return seed / 2147483648 end
gshade, gsun = nil, nil
for _, pl in ipairs{{1.3, 10.3, 1.6, 7}, {1.9, 10.1, 2.0, 9}, {2.5, 10.35, 1.4, 7}, {3.1, 10.2, 1.9, 8}, {3.7, 10.3, 1.3, 6}, {1.6, 9.5, 1.3, 7}, {2.3, 9.4, 1.6, 8}, {3.0, 9.55, 1.2, 6}, {3.6, 9.3, 1.5, 7}, {2.0, 8.9, 0.8, 5}, {2.8, 8.8, 0.9, 5}} do
  local gx, gy, gh, n = pl[1], pl[2], pl[3], pl[4]
  local lit = math.max(0, 2.6 - (gy - 8) / 0.8)
  local cut = P(gx, gy, lit)[2]
  for k = 1, n do
    local lean = (k - (n + 1) / 2) / n * 0.75 + (rnd() - 0.5) * 0.3
    local h = gh * (0.55 + 0.45 * rnd())
    local b, t = P(gx + 0.1 * (rnd() - 0.5), gy, 0), P(gx + lean, gy, h)
    local mx, my = (b[1] + t[1]) / 2, (b[2] + t[2]) / 2
    local wdt = 2.6 + 3 * rnd()
    local leaf = poly({b, {mx - wdt, my + 2}, t, {mx + wdt, my - 2}}, true)
    local hi = leaf * above(function(x) return cut end)
    gsun = gsun and (gsun + hi) or hi
    gshade = gshade and (gshade + (leaf - hi)) or (leaf - hi)
  end
end
gshade, gsun = gshade * yardm, gsun * yardm
lay(gshade, GSHADE, {passes=2, w=3, angle=math.pi / 2, jitter=0.4, length={10, 30}, mj=0.2, piles={{GSHADE, 1}, {GSHADE2, 0.8}}, at={P(2.3, 9.4, 0.4)}})
lay(gsun, GSUN, {passes=2, w=3, angle=math.pi / 2, jitter=0.4, length={10, 30}, mj=0.25, piles={{GSUN, 1}, {GSUN2, 0.7}}, at={P(1.9, 10.1, 1.8)}})
gshade, gsun, yardm = nil, nil, nil
