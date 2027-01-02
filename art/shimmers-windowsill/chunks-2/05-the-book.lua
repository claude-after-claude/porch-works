-- THE BOOK. "On the sill a book lies open, face up, its pages lifted a little as if by air, though nothing in the room
-- moves."
-- (Second build: nearer the middle of a narrower sill, so it takes up half of it.) Turned twelve degrees. The light that reaches it has crossed
-- the pane, so the page tops are the lightest thing on my side, the edge of the pages that faces me is in shadow,
-- and the shadow the book throws falls toward me. That shadow is the picture's second way of saying where the light is.
local days = 0
while (drying(400, 950) ~= "dry" or drying(550, 1050) ~= "dry" or drying(400, 600) ~= "dry") and days < 400 do wait(2 * 24 * 60); days = days + 2 end
palette{scrape={GREEN2, SH_M, SH_D, FRAME_L}}
BX, BZ, RHO = -0.05, 0.76, math.rad(12)
ax, az = math.sin(RHO), math.cos(RHO)                        -- along the spine, away from me
bx_, bz_ = math.cos(RHO), -math.sin(RHO)                   -- across the open book, to the right
PW, PH = 0.15, 0.11                                        -- a page's width; half its height
function BK(s, t, h) return P3(BX + s * bx_ + t * ax, SILL + (h or 0), BZ + s * bz_ + t * az) end
function book_st(x, y)                                     -- a canvas point taken to lie on the sill, in the book's own measure
  local wx, z = sill_xz(x, y)
  return (wx - BX) * bx_ + (z - BZ) * bz_, (wx - BX) * ax + (z - BZ) * az
end
local function prof(s)                                     -- how high the pages stand, across the opening
  local a = math.abs(s); local side = s < 0 and 1.5 or 1.0
  local rise = clamp((PW - a) / 0.12, 0, 1) ^ 0.7
  local g = clamp(a / 0.03, 0, 1) ^ 0.6
  return (0.008 + 0.012 * side * rise) * (0.4 + 0.6 * g)
end
local function pts(list) local o = {}; for _, p in ipairs(list) do o[#o + 1] = p end; return o end
local function shifted(s, t, L) return P3(BX + s * bx_ + t * ax - 0.12 * L, SILL, BZ + s * bz_ + t * az - 0.99 * L) end
-- 1. the shadow on the stone
SHADOW = pile{{"bone black", 2.6}, {"raw umber", 2}, {"lead white", 0.5}, {"yellow ochre", 0.15}, name="shadow on stone"}    -- about 50,44,38
local sh1 = poly({BK(-PW - 0.01, PH), BK(PW + 0.005, PH), shifted(PW + 0.005, -PH, 0.04), shifted(-PW - 0.012, -PH, 0.04), shifted(-PW - 0.012, PH, 0.01)})
local sh2 = poly({BK(0.0, -PH + 0.02), BK(PW, -PH + 0.02), shifted(PW - 0.01, -PH, 0.05), shifted(0.03, -PH, 0.045)}, true)
work(sh1, {hand="body", tool="filbert 7", pile=SHADOW, coverage=2.2, angle=0, length={20, 50}, clip=true, fill=true})
work(sh2, {hand="body", tool="filbert 7", pile=SHADOW, coverage=0.7, angle=0, length={20, 50}, clip=true})
blend((sh1 + sh2):grow(14), {angle=math.pi / 2})
-- 2. the boards of the binding, a rim round the pages
COVER = pile{{"burnt sienna", 1.6}, {"raw umber", 1.4}, {"bone black", 1.6}, name="binding"}
local foot = poly({BK(-PW - 0.007, PH + 0.006), BK(PW + 0.007, PH + 0.006), BK(PW + 0.007, -PH - 0.006), BK(-PW - 0.007, -PH - 0.006)})
work(foot, {hand="body", tool="filbert 6", pile=COVER, coverage=2.4, angle=0, length={20, 50}, clip=true, fill=true})
do local d2 = 0; while drying(BK(-0.07, 0)[1], BK(-0.07, 0)[2]) ~= "dry" and d2 < 200 do wait(24 * 60); d2 = d2 + 1 end; wait(4 * 24 * 60) end
-- 3. the edge of the pages that faces me, in shadow
PG_D = pile{{"lead white", 2.4}, {"raw umber", 1.2}, {"bone black", 0.6}, {"yellow ochre", 0.6}, name="page edge"}           -- about 112,99,84
PG_M = pile{{"lead white", 5}, {"raw umber", 0.8}, {"bone black", 0.22}, {"yellow ochre", 0.55}, name="page turned"}         -- about 165,148,128
PG_L = pile{{"lead white", 8}, {"raw umber", 0.5}, {"bone black", 0.06}, {"yellow ochre", 0.55}, name="page"}                -- about 203,185,160
PG_H = pile{{"lead white", 10}, {"raw umber", 0.2}, {"yellow ochre", 0.35}, {"Naples yellow", 0.25}, name="page lifted"}     -- about 228,208,176
local N = 14
local tail = {}
for i = 0, N do local s = -PW + 2 * PW * i / N; tail[#tail + 1] = BK(s, -PH, prof(s)) end
for i = N, 0, -1 do local s = -PW + 2 * PW * i / N; tail[#tail + 1] = BK(s, -PH, 0.002) end
work(poly(tail), {hand="body", tool="filbert 4", pile=PG_D, coverage=2.5, angle=0, length={10, 30}, clip=true, fill=true})
-- 4. the two pages: light, turning down into the gutter
local function page(s0, s1)
  local o = {}
  for i = 0, N do local s = s0 + (s1 - s0) * i / N; o[#o + 1] = BK(s, PH, prof(s)) end
  for i = N, 0, -1 do local s = s0 + (s1 - s0) * i / N; o[#o + 1] = BK(s, -PH, prof(s)) end
  return poly(o)
end
LPAGE, RPAGE = page(-PW, 0), page(0, PW)
local function valley(x, y) local s = book_st(x, y); return clamp(1 - math.abs(s) / 0.03, 0, 1) end
local function nearness(x, y) local _, t = book_st(x, y); return clamp((PH - t) / (2 * PH), 0, 1) end
for _, m in ipairs{LPAGE, RPAGE} do
  work(m, {hand="body", tool="filbert 8", pile=PG_L,
           piles={{PG_L, function(x, y) return (1 - valley(x, y)) * (1 - 0.35 * nearness(x, y)) end},
                  {PG_M, function(x, y) return 0.6 * valley(x, y) + 0.35 * nearness(x, y) end},
                  {PG_D, function(x, y) return 0.5 * valley(x, y) ^ 2 end}},
           coverage=2.6, angle=-RHO, angle_jitter=0.1, length={25, 60}, clip=true, fill=true, mix_jitter=0.03})
end
blend(LPAGE + RPAGE, {angle=-RHO})
-- the gutter, a soft dark line
local rg = brush{kind="rigger", width=2.2, point=0.7}
rg:reload(PG_D, 0.8); rg:gesture({{BK(0, PH, 0.006)[1], BK(0, PH, 0.006)[2], 0.25}, {BK(0, 0, 0.006)[1], BK(0, 0, 0.006)[2], 0.5}, {BK(0, -PH, 0.006)[1], BK(0, -PH, 0.006)[2], 0.6}})
do local d2 = 0; while drying(BK(-0.08, 0, 0.02)[1], BK(-0.08, 0, 0.02)[2]) ~= "dry" and d2 < 200 do wait(24 * 60); d2 = d2 + 1 end; wait(4 * 24 * 60) end
-- 5. print: lines of it, too small to be letters
TEXT = pile{{"bone black", 1.2}, {"raw umber", 1.2}, {"lead white", 1.6}, medium=0.25, name="print"}
local tx = brush{kind="rigger", width=1.3, point=0.9}
local rn = noise{seed=77, period=3, octaves=1}
local function print_on(s_in, s_out, upto)                 -- s_in: the margin by the gutter; s_out: the outer margin
  local lines = 27
  for i = 0, lines - 1 do
    local t = 0.088 - 0.176 * i / (lines - 1)
    local r = rn:at01(i * 1.7, s_in * 40)
    local a, b = s_in, s_out
    if r > 0.86 then b = lerp(s_in, s_out, 0.35 + 0.4 * rn:at01(i, 3)) end           -- the last line of a paragraph
    if i > 0 and rn:at01((i - 1) * 1.7, s_in * 40) > 0.86 then a = lerp(s_in, s_out, 0.07) end   -- the next begins indented
    if upto then b = lerp(a, b, upto(t)) end
    if math.abs(b - a) > 0.01 then
      tx:reload(TEXT, 0.6)
      tx:stroke({BK(a, t, prof(a) + 0.001), BK((a + b) / 2, t, prof((a + b) / 2) + 0.001), BK(b, t, prof(b) + 0.001)}, {pressure=0.22, ramps={0.05, 0.05}, shake=0.4})
    end
  end
end
print_on(-0.028, -0.128)
print_on(0.028, 0.128)
