-- "Round the stack, where things stood yesterday, the things are gone and their shapes are still there in the dust:
-- a ring, a long narrow shape, a square."
-- A place where something stood is the table without its dust: darker and warmer than the dust round it. In the low
-- light that difference is plain; in the part of the table still in the night it is nearly nothing, and I leave it
-- nearly nothing. The ring is where a cup stood. The long narrow shape is where the pen lay. The square is the ink.
local days = 0
while (drying(850, 540) ~= "dry" or drying(800, 350) ~= "dry" or drying(830, 240) ~= "dry") and days < 400 do wait(2 * 24 * 60); days = days + 2 end
wait(4 * 24 * 60)
palette{scrape={ROOM}}
WOOD_N = pile{{"bone black", 2.2}, {"raw umber", 2}, {"burnt sienna", 0.5}, name="bare wood, night"}                                     -- 52,44,38
WOOD_L = pile{{"raw umber", 1.8}, {"burnt sienna", 1.25}, {"yellow ochre", 0.7}, {"lead white", 0.2}, {"bone black", 0.6}, name="bare wood, lit"}   -- about 108,78,58
RING_C = {0.19, 0.42}; PEN_A, PEN_B = {0.125, 0.555}, {0.265, 0.60}; SQ_C = {0.245, 0.72}
local function level_ring(c, r, n) local o = {}; for i = 0, (n or 48) - 1 do local a = 2 * math.pi * i / (n or 48); o[#o + 1] = P3(c[1] + r * math.cos(a), 0, c[2] + r * math.sin(a)) end; return o end
local ringm = poly(level_ring(RING_C, 0.04)) - poly(level_ring(RING_C, 0.027))
local dx, dz = PEN_B[1] - PEN_A[1], PEN_B[2] - PEN_A[2]; local n = math.sqrt(dx * dx + dz * dz); local nx, nz = -dz / n * 0.0065, dx / n * 0.0065
local penpts = {P3(PEN_A[1] + nx, 0, PEN_A[2] + nz), P3(PEN_B[1] + nx * 0.5, 0, PEN_B[2] + nz * 0.5), P3(PEN_B[1] + dx / n * 0.012, 0, PEN_B[2] + dz / n * 0.012),
                P3(PEN_B[1] - nx * 0.5, 0, PEN_B[2] - nz * 0.5), P3(PEN_A[1] - nx, 0, PEN_A[2] - nz), P3(PEN_A[1] - dx / n * 0.005, 0, PEN_A[2] - dz / n * 0.005)}
local penm = poly(penpts, true)
local sqm = poly(quad(SQ_C[1], SQ_C[2], 0.06, 0.06, math.rad(10)))
SHAPES = {ringm, penm, sqm}
for i, m in ipairs(SHAPES) do
  work(m, {hand="body", tool="filbert 5", pile=WOOD_N,
           piles={{WOOD_N, function(x, y) return 1 - lit_at(x, y) end}, {WOOD_L, function(x, y) return lit_at(x, y) end}},
           coverage=2.6, clip=true, angle=0.34, length={15, 40}, mix_jitter=0.03, fill=true})
  blend(m:grow(3), {angle=0.34})                         -- dust has no hard edge
end
