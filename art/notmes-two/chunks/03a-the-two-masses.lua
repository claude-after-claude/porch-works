KEEP = nil
palette{scrape={TERR, TERR2, LIP, BLK, BLKL, SHAD, GNDS}}
-- THE TWO. One shape, twice. North view (left): the sun is on my left and a little behind me, so it is on the
-- face: light, a turning tone, shade down the gutter side. South view (right): the sun is beyond the face to my
-- right, so the face is all shade, redder and darker low down, greened a little from the ground.
ORL = pile{{"lead white", 3}, {"chrome yellow", 0.5}, {"vermilion", 0.25}, {"yellow ochre", 1.5}, name="orange, lit"}
ORM = pile{{"vermilion", 0.8}, {"chrome yellow", 0.4}, {"burnt sienna", 0.8}, {"yellow ochre", 2}, {"lead white", 0.5}, name="orange, turning"}
ORS = pile{{"burnt sienna", 2}, {"vermilion", 0.3}, {"raw umber", 0.8}, {"bone black", 0.15}, name="orange, shade"}
ORD = pile{{"burnt sienna", 2}, {"raw umber", 1}, {"bone black", 0.4}, {"vermilion", 0.3}, name="orange, deep shade"}
TOPC = pile{{"burnt sienna", 1.5}, {"lead white", 0.9}, {"cobalt blue", 0.12}, {"raw umber", 0.6}, name="shade, top planes, from the sky"}
BNC = pile{{"burnt sienna", 1.2}, {"raw umber", 1}, {"viridian", 0.5}, {"yellow ochre", 0.8}, name="shade, greened from the ground"}
function U(cx, r) return function(x) return (x - cx) / r end end
function north_figure()
  local ut, uh = U(CXN, 150), U(CXN, 98)
  lay(TN, ORM, {w=10, angle=math.pi / 2, length={30, 80}, mj=0.08, passes=1, piles={
    {ORL, function(x, y) return clamp((0.05 - ut(x)) / 0.4, 0, 1) end},
    {ORM, function(x, y) return clamp(1 - math.abs(ut(x) - 0.2) / 0.35, 0, 1) end},
    {ORS, function(x, y) return clamp((ut(x) - 0.3) / 0.3, 0, 1) end}}})
  lay(KN, ORS, {w=7, angle=math.pi / 2, length={20, 50}, passes=1, piles={{ORS, 1}, {ORD, function(x, y) return clamp((x - CXN + 10) / 40, 0, 1) end}}})
  -- the head's shadow on the chest, thrown right and down
  lay(poly({{CXN - 34, 478}, {CXN + 100, 478}, {CXN + 128, 528}, {CXN + 60, 566}, {CXN - 4, 530}}, true) * TN, ORS, {w=7, angle=math.pi / 2, length={20, 50}, passes=1})
  lay(HN, ORM, {w=8, angle=math.pi / 2, length={25, 70}, mj=0.08, passes=1, piles={
    {ORL, function(x, y) return clamp((0.12 - uh(x)) / 0.35, 0, 1) * clamp((438 - y) / 50, 0, 1) end},
    {ORM, function(x, y) return clamp(1 - math.abs(uh(x) - 0.32) / 0.3, 0, 1) + 0.9 * clamp((y - 395) / 45, 0, 1) end},
    {ORS, function(x, y) return clamp((uh(x) - 0.45) / 0.22, 0, 1) end}}})
end
function south_figure()
  -- all in shade, and still a round thing: the planes that face up take the sky (cooler, lighter), the middle is
  -- the shade itself, the dark runs down just inside the rim and under the jaw, the lower cheeks green a little
  local uh = U(CXS, 98); local function v(y) return (y - 176) / 272 end
  lay(TS, ORS, {w=10, angle=math.pi / 2, length={30, 80}, mj=0.1, passes=1, piles={
    {TOPC, function(x, y) return 1.2 * clamp((548 - y) / 50, 0, 1) end},
    {ORS, function(x, y) return clamp((y - 520) / 40, 0, 1) end},
    {ORD, function(x, y) return 0.9 * clamp((x - CXS - 60) / 60, 0, 1) end},
    {BNC, function(x, y) return 0.7 * clamp((y - 575) / 50, 0, 1) end}}})
  lay(KS, ORD, {w=7, angle=math.pi / 2, length={20, 50}, passes=1})
  lay(HS, ORS, {w=8, angle=math.pi / 2, length={25, 70}, mj=0.1, passes=1, piles={
    {TOPC, function(x, y) return 1.3 * clamp((0.36 - v(y)) / 0.26, 0, 1) * clamp((0.75 - uh(x)) / 0.4, 0, 1) end},
    {ORS, function(x, y) return clamp((v(y) - 0.16) / 0.2, 0, 1) end},
    {ORD, function(x, y) return 1.3 * clamp((uh(x) - 0.38) / 0.3, 0, 1) + 1.1 * clamp((v(y) - 0.8) / 0.14, 0, 1) end},
    {BNC, function(x, y) return 0.9 * clamp((v(y) - 0.5) / 0.2, 0, 1) * clamp((0.86 - v(y)) / 0.1, 0, 1) * clamp(1 - math.abs(uh(x) + 0.15) / 0.6, 0, 1) end}}})
end
FIG = {{CXN - 60, 300}, {CXN + 75, 320}, {CXN, 520}, {CXN - 110, 590}, {CXN + 110, 590}, {CXN, 460}, {CXS - 60, 300}, {CXS + 60, 330}, {CXS, 520}, {CXS - 110, 590}, {CXS + 110, 590}, {CXS, 460}}
north_figure(); south_figure()
