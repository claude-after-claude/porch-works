-- THE BOAT. "One white paper boat against its rim."
-- Folded the way every child folds one: a hull with two raised points and a peak in the middle. It lies against the
-- near rim, left of the tower's foot, side on to me. The light is behind it, so what faces me is in shadow, cool
-- from the blue all round it; the peak, being one thickness of paper against the light, glows; the top edges are the
-- white.
local days = 0
while (drying(420, 950) ~= "dry" or drying(500, 900) ~= "dry") and days < 400 do wait(2 * 24 * 60); days = days + 2 end
wait(5 * 24 * 60)
palette{scrape={TW_L, TW_D, SB_K, SB_D, SB_M, METAL, GLOW_D}}
PAPER = pile{{"lead white", 10}, {"Naples yellow", 0.3}, {"cobalt blue", 0.03}, name="paper"}                                  -- 215,211,181
PAPER_G = pile{{"lead white", 7}, {"Naples yellow", 1.0}, {"yellow ochre", 0.5}, {"raw umber", 0.25}, name="paper against the light"}   -- about 205,180,130
PAPER_S = pile{{"lead white", 5}, {"cobalt blue", 0.35}, {"raw umber", 0.6}, {"bone black", 0.15}, name="paper in shadow"}     -- 125,133,156
PAPER_K = pile{{"lead white", 2.4}, {"cobalt blue", 0.4}, {"raw umber", 0.8}, {"bone black", 0.5}, name="paper, deep shadow"}  -- about 75,82,100
local A = math.rad(243)
local bcx, bcz = 0.047 * math.cos(A), SZ + 0.047 * math.sin(A)
local ux, uz = -math.sin(A), math.cos(A)                  -- along the boat
local vx, vz = -math.cos(A), -math.sin(A)                 -- across it, toward the middle of the saucer
if uz > 0 then ux, uz = -ux, -uz end
function BT(s, t, h) return P3(bcx + s * ux + t * vx, H_W + (h or 0), bcz + s * uz + t * vz) end      -- s along, t across (minus is toward me), h up
local L2, B2 = 0.026, 0.009
local function gun(s) return 0.010 + 0.011 * (math.abs(s) / L2) ^ 2 end                    -- the gunwale's height along the boat
local function half(s) return B2 * (1 - (math.abs(s) / L2) ^ 2) end                        -- half the beam there
-- the far side of the hull, seen from inside over the near gunwale: lit
local inner = {}
for i = 0, 12 do local s = -L2 + 2 * L2 * i / 12; inner[#inner + 1] = BT(s, half(s), gun(s)) end
for i = 12, 0, -1 do local s = -L2 + 2 * L2 * i / 12; inner[#inner + 1] = BT(s, -half(s), gun(s)) end
work(poly(inner), {hand="body", tool="filbert 4", pile=PAPER, piles={{PAPER, 0.75}, {PAPER_G, 0.25}}, coverage=3, clip=true, angle=0, length={10, 30}, fill=true})
-- the near side of the hull: in shadow, a little lighter toward the gunwale
local near = {}
for i = 0, 12 do local s = -L2 + 2 * L2 * i / 12; near[#near + 1] = BT(s, -half(s), gun(s)) end
for i = 12, 0, -1 do local s = -L2 * 0.82 + 2 * L2 * 0.82 * i / 12; near[#near + 1] = BT(s, -half(s) * 0.55, 0) end
local nearm = poly(near)
local wy = select(2, PR(bcx, H_W, bcz))
work(nearm, {hand="body", tool="filbert 4", pile=PAPER_S, piles={{PAPER_S, function(x, y) return clamp(1.2 - (y - wy + 26) / 40, 0.2, 1) end}, {PAPER_K, function(x, y) return clamp((y - wy + 26) / 40, 0, 1) end}},
             coverage=3, clip=true, angle=0, length={10, 30}, fill=true})
do local d2 = 0; while drying(BT(0, 0, 0.012)[1], BT(0, 0, 0.012)[2]) ~= "dry" and d2 < 100 do wait(24 * 60); d2 = d2 + 1 end; wait(3 * 24 * 60) end
-- the peak: one thickness of paper with the lamp behind it
local peak = poly({BT(-0.012, -0.003, 0.010), BT(0.012, -0.003, 0.010), BT(0, 0, 0.031)})
work(peak, {hand="body", tool="filbert 4", pile=PAPER_G, piles={{PAPER_G, 0.8}, {PAPER_S, 0.2}}, coverage=3, clip=true, angle=math.pi / 2, length={10, 28}, fill=true})
-- the white: the gunwale's edge, the peak's far edge
local eb = brush{kind="rigger", width=1.8, point=0.6, lay=2}
local g = {}
for i = 0, 12 do local s = -L2 + 2 * L2 * i / 12; local p = BT(s, -half(s), gun(s)); g[#g + 1] = {p[1], p[2], 0.35} end
eb:reload(PAPER, 1); eb:gesture(g)
local pa, pb, pc = BT(-0.012, -0.003, 0.010), BT(0, 0, 0.031), BT(0.012, -0.003, 0.010)
eb:reload(PAPER, 1); eb:gesture({{pb[1], pb[2], 0.15}, {pc[1], pc[2], 0.4}})
-- the boat as the water has it: only a pale sliver between hull and rim
local refl = {}
for i = 0, 12 do local s = -L2 * 0.82 + 2 * L2 * 0.82 * i / 12; refl[#refl + 1] = BT(s, -half(s) * 0.55, 0) end
for i = 12, 0, -1 do local s = -L2 * 0.8 + 2 * L2 * 0.8 * i / 12; local p = BT(s, -half(s) * 0.55, 0); refl[#refl + 1] = {p[1], p[2] + 9 * (1 - (s / L2) ^ 2) + 2} end
local reflm = poly(refl) * WATERM - nearm
work(reflm, {hand="body", tool="filbert 3", pile=PAPER_K, coverage=2, clip=true, angle=0, length={8, 20}})
