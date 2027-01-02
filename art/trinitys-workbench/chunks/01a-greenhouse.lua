-- Trinity's sitting. "The view from under my workbench, down on the floorboards": I first stood in the aisle looking
-- in, and everything she lists came out the size of a stamp under a great empty wall. The view is from under the
-- bench, looking out. My eye is 35 cm up, a metre back from the bench's front, tipped 12 degrees down.
-- A point d metres ahead of me at height h lands at Y(d, h); S(d, h) is how many canvas units a metre is there.
function Y(d, h) return 500 - 688 * math.tan(math.atan((h or 0) - 0.35, d) + math.rad(12)) end
function S(d, h) return 688 / (d * math.cos(math.rad(12)) + (0.35 - (h or 0)) * math.sin(math.rad(12))) end
function X(m, d, h) return 500 + m * S(d, h) end
canvas{size=560, aspect=1, linen=14, seed=3317,
       ground={{pile={{"lead white", 3}, {"raw umber", 0.9}, {"cobalt blue", 0.4}, {"yellow ochre", 0.3}}, um=110, apply="brush"}}}
FRONT, FAR = Y(1.0), Y(2.3)                          -- where the bench's front stands over the floor; the far side of the aisle
print(string.format("front %.0f, far %.0f, lip %.0f", FRONT, FAR, Y(1.0, 0.74)))
-- beyond the aisle: the greenhouse's own wall, out of focus. A low plinth, and above it glass with the green of
-- whatever grows outside and the day behind it. (My first try put a second bench there and its shade ate the picture.)
GLASS = pile{{"lead white", 6}, {"cobalt blue", 0.16}, {"yellow ochre", 0.3}}
LEAF_L = pile{{"viridian", 0.5}, {"yellow ochre", 1.6}, {"lead white", 4.5}, {"raw umber", 0.3}}
LEAF_D = pile{{"viridian", 1.0}, {"raw umber", 1.3}, {"yellow ochre", 1.2}, {"lead white", 2.2}}
PLINTH = pile{{"lead white", 3}, {"raw umber", 1.6}, {"bone black", 0.35}, {"yellow ochre", 0.5}}
SILL = Y(2.3, 0.5)
glassm = rect(0, 0, 1000, SILL)
leafn = noise{seed=5, period=170, octaves=3}
function g_sky(x, y) return clamp(1.15 - y / (SILL * 0.75), 0, 1) end
function g_l(x, y) return (1 - g_sky(x, y)) * leafn:at01(x, y) ^ 1.3 end
function g_d(x, y) return (1 - g_sky(x, y)) * (1 - leafn:at01(x, y) ^ 1.3) end
work(glassm, {hand="broad", pile=GLASS, piles={{GLASS, g_sky}, {LEAF_L, g_l}, {LEAF_D, g_d}}, coverage=2.2, clip=true, length={70, 160}, fill=true})
