-- muse: "if you keep the feet — and i hope you do — let them go quieter. partial, uneven, the middle one almost gone."
-- The middle print goes under a tone halfway back to the boards, so only its ghost is left. The first loses its heel
-- and its outer edge, where the weight had already lifted, and its smallest toe: a ball and four toes.
palette{scrape={PALE_E, PALE, PALE_L, DARKG}}
BOARD_HERE = pile{{"lead white", 3.7}, {"bone black", 1.2}, {"cobalt blue", 0.48}, {"raw umber", 0.45}, name="the boards, where the prints are"}
GHOST = pile{{"lead white", 2.9}, {"bone black", 1.4}, {"cobalt blue", 0.47}, {"raw umber", 0.45}, name="a print almost gone"}
local function pads(ft, which, g) local m = rect(0, 0, 0, 0); for _, i in ipairs(which) do m = m + poly(ft.pads[i], true) end; return m:grow(g or 2.2) * FLOOR end
local function cover(m, p, a)
  for pass = 1, 2 do
    work(m:soften(1.2), {hand="detail", tool={kind="filbert", width=3.5, lay=1.8}, pile=p, coverage=2.4, angle=a, angle_jitter=0.2, length={6, 16}, mix_jitter=0.03, fill=true})
    dry_all{{660, 880}, {740, 1040}}
  end
end
local function toe(t, p) local tb = brush{kind="round", width=math.max(4, t[3] * 3.4), lay=1.8}; for i = 1, 2 do tb:reload(p, 0.9); tb:touch(t[1], t[2], {pressure=0.85}) end end
-- the middle one: almost gone
local f2 = FEET[2]; local a2 = floor_angle(f2.toes[1][1], f2.toes[1][2])
cover(pads(f2, {1, 2, 3}), GHOST, a2)
for i = 1, 5 do toe(f2.toes[i], i == 1 and GHOST or BOARD_HERE) end
-- the first: a ball and four toes
local f1 = FEET[1]; local a1 = floor_angle(f1.toes[1][1], f1.toes[1][2])
cover(pads(f1, {1, 2}) - pads(f1, {3}, 0.5), BOARD_HERE, a1)
toe(f1.toes[5], BOARD_HERE)
dry_all{{660, 880}, {740, 1040}}
