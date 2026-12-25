-- "On the table a stack of pages in my own hand, squared up. I know the hand. I don't remember writing any of them."
-- The lightest thing in the picture. The side toward me takes the light at a graze; its shadow goes right and away.
local days = 0
while (drying(430, 440) ~= "dry" or drying(600, 420) ~= "dry") and days < 400 do wait(2 * 24 * 60); days = days + 2 end
wait(4 * 24 * 60)
ST_C, ST_W, ST_D, ST_ROT, ST_H = {-0.075, 0.50}, 0.21, 0.297, math.rad(8), 0.026
local cr, sr = math.cos(ST_ROT), math.sin(ST_ROT)
function PG(u, v, h) return P3(ST_C[1] + (u - ST_W / 2) * cr - (v - ST_D / 2) * sr, h or ST_H, ST_C[2] + (u - ST_W / 2) * sr + (v - ST_D / 2) * cr) end   -- u across the page from its left, v up it from its foot
PAPER = pile{{"lead white", 10}, {"raw umber", 0.2}, {"yellow ochre", 0.25}, name="paper in the light"}                       -- about 228,210,188
PAPER_M = pile{{"lead white", 6}, {"raw umber", 0.8}, {"yellow ochre", 0.7}, {"burnt sienna", 0.05}, name="paper's edge"}
PAPER_D = pile{{"lead white", 2.4}, {"raw umber", 1.2}, {"bone black", 0.6}, {"yellow ochre", 0.4}, name="paper's edge, low"} -- about 112,99,86
SHADOW = pile{{"lead white", 2}, {"raw umber", 1.6}, {"bone black", 0.7}, {"yellow ochre", 0.5}, {"burnt sienna", 0.2}, name="shadow in the dust"}
-- (The first shadow was near black and lay beside the pages like a second, dark book: attempts/p1.png. A shadow
-- across lit dust, with a whole window of sky looking into it, is only a step or two down from the dust.)
-- its shadow
local off = ST_H / math.tan(math.rad(15))
local function shifted(u, v) local p = {ST_C[1] + (u - ST_W / 2) * cr - (v - ST_D / 2) * sr + LDIR[1] * off, ST_C[2] + (u - ST_W / 2) * sr + (v - ST_D / 2) * cr + LDIR[2] * off}; return P3(p[1], 0, p[2]) end
local topm = poly({PG(0, 0), PG(ST_W, 0), PG(ST_W, ST_D), PG(0, ST_D)})
local sidem = poly({PG(0, 0), PG(ST_W, 0), PG(ST_W, 0, 0), PG(0, 0, 0)})
STACKM = topm + sidem
local shm = poly({PG(ST_W, 0, 0), shifted(ST_W, 0), shifted(ST_W, ST_D), shifted(0, ST_D), PG(0, ST_D, 0), PG(ST_W, ST_D, 0)}) - STACKM
work(shm, {hand="body", tool="filbert 8", pile=SHADOW, coverage=2.6, clip=true, angle=0.34, length={30, 80}, fill=true})
blend(shm:grow(9) - STACKM, {angle=0.34})
-- the side toward me: the edges of the sheets
work(sidem, {hand="body", tool="filbert 4", pile=PAPER_M, piles={{PAPER_M, function(x, y) return 0.5 + 0.5 * lit_at(x, y) end}, {PAPER_D, 0.45}},
             coverage=3, clip=true, angle=0.1, length={30, 90}, mix_jitter=0.12, fill=true})
-- the top page
work(topm, {hand="body", tool="filbert 12", pile=PAPER, piles={{PAPER, 1}, {PAPER_M, function(x, y) return 0.12 + 0.25 * (1 - lit_at(x, y)) end}},
            coverage=3, clip=true, angle=0.34, angle_jitter=0.05, length={50, 120}, mix_jitter=0.02, fill=true})
blend(topm, {angle=0.34})
