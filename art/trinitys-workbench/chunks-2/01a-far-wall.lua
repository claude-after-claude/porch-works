-- Trinity's sitting, SECOND BUILD. Her correction (words.txt): the stool "balancing politely on its foot ring and the
-- rim of its seat, tucked parallel to the bench leg"; it should be "dumped flat on its side with its weight actually
-- given up to the floorboards, splayed legs sticking out into the aisle"; "the stool itself is standing right in the
-- beam's path — its legs and round seat should be throwing a real, awkward shadow leftward across the boards"; and
-- the long top leg is the bare one. Eye where it was: 35 cm up, a metre back from the bench's front.
-- Painted the other way this time: tones first, each plane quiet, edges of tone masses, things last.
T12 = math.rad(12)
function Y(d, h) return 500 - 688 * math.tan(math.atan((h or 0) - 0.35, d) + T12) end
function S(d, h) return 688 / (d * math.cos(T12) + (0.35 - (h or 0)) * math.sin(T12)) end
function X(m, d, h) return 500 + m * S(d, h) end
function P3(m, d, h) return {X(m, d, h), Y(d, h)} end
function depth(y) return 0.35 / math.tan(T12 - math.atan((500 - y) / 688)) end     -- how far off a floor point at canvas y is
FRONT, FAR, LIP, SILL = Y(1.0), Y(2.3), Y(1.0, 0.74), Y(2.3, 0.5)
-- The sun comes over the far wall, high and from the right, so a point h up throws its shadow KM*h to the left and
-- KD*h toward me. The patch on the floor: from the far wall's foot to a line 11 cm in under the bench's front, where
-- the bench top cuts it off.
KM, KD = 0.80, 0.15
PA0, PB0, PA1, PB1, PD0, PD1 = -0.48, 0.30, -0.68, 0.11, 2.3, 0.89
function patch_at(d) local f = (PD0 - d) / (PD0 - PD1); return PA0 + (PA1 - PA0) * f, PB0 + (PB1 - PB0) * f end
function lit(m, d, h) local dd = d - KD * h; local a, b = patch_at(dd); return dd >= PD1 and dd <= PD0 and m - KM * h >= a and m - KM * h <= b end
print(string.format("front %.0f, far %.0f, lip %.0f, sill %.0f", FRONT, FAR, LIP, SILL))

canvas{size=560, aspect=1, linen=14, seed=3318,
       ground={{pile={{"lead white", 2.2}, {"raw umber", 1.4}, {"bone black", 0.9}}, um=100, apply="brush"}}}

-- BEYOND THE AISLE, out of focus: glass with whatever grows behind it, the day coming through; under it a low wall
-- seen from its shaded side. One pale mass and one middle-dark band, nothing in either that holds the eye.
GLASS = pile{{"lead white", 10}, {"cobalt blue", 0.04}, {"yellow ochre", 0.25}, {"raw umber", 0.12}, name="glass"}                 -- 211,201,191
LEAF_L = pile{{"viridian", 0.4}, {"yellow ochre", 1.1}, {"lead white", 7}, {"raw umber", 0.3}, name="leaf light"}                 -- about 183,181,144
LEAF_D = pile{{"viridian", 0.8}, {"raw umber", 0.8}, {"yellow ochre", 1.0}, {"lead white", 4}, {"bone black", 0.25}, name="leaf"} -- about 135,140,116
WALL = pile{{"lead white", 3.2}, {"raw umber", 1.5}, {"bone black", 0.6}, {"yellow ochre", 0.35}, name="low wall"}                 -- a warm grey a step under the aisle
glassm = rect(0, 0, 1000, SILL + 4)
leafn = noise{seed=11, period=520, octaves=1}
function high(x, y) return clamp(1.2 - y / (SILL * 0.7), 0, 1) end
function g_l(x, y) return 0.9 * (1 - high(x, y)) * leafn:at01(x, y) end
function g_d(x, y) return 0.35 * (1 - high(x, y)) * (1 - leafn:at01(x, y)) ^ 2 end
work(glassm, {hand="body", tool="filbert 18", pile=GLASS, piles={{GLASS, function(x, y) return 1 + high(x, y) end}, {LEAF_L, g_l}, {LEAF_D, g_d}},
              coverage=2.6, clip=true, angle=0, angle_jitter=0.04, length={160, 320}, mix_jitter=0.02, fill=true})
blend(glassm, {angle=0})
-- the glazing bars: a little darker than the day, and soft
BAR = pile{{"lead white", 6}, {"raw umber", 0.9}, {"bone black", 0.3}, {"yellow ochre", 0.2}, name="bar"}
for i, m in ipairs{-1.62, -0.98, -0.34, 0.31, 0.96, 1.6} do
  work(rect(X(m, 2.3, 0.6) - 5, 0, 10, SILL), {hand="body", tool="filbert 8", pile=BAR, coverage=1.6, clip=true, angle=math.pi / 2, fill=true})
end
blend(glassm, {angle=0})
wallm = rect(0, SILL, 1000, FAR - SILL + 3)
work(wallm, {hand="body", tool="filbert 16", pile=WALL, coverage=2.4, clip=true, angle=0, length={90, 200}, mix_jitter=0.04, fill=true})
blend(wallm, {angle=0})
blend(rect(0, SILL - 7, 1000, 14), {angle=0})         -- where the wall's top meets the glass: soft
