KEEP = nil
palette{scrape={MESAL, MESAL2, MESAS, MESAG, TOWL, TOWS, BLK, BLKL, SHAD, GND}}
-- THE TWO, painted by one set of instructions run twice. Wide red armour, no neck: bright red, its upper planes a
-- little lighter where the light lands, and darker red panels set on it.
REDB = pile{{"vermilion", 2}, {"burnt sienna", 1}, {"lead white", 0.3}, name="armour red"}
REDL = pile{{"vermilion", 2}, {"yellow ochre", 1}, {"lead white", 1}, name="armour red, lit planes"}
REDD = pile{{"vermilion", 0.8}, {"burnt sienna", 2}, {"bone black", 0.35}, name="armour, dark panels"}
function panels(cx)
  -- no plate down the middle: under a face it reads as a neck. A darker panel set into each shoulder, and a dark
  -- band along the bottom.
  local m = ribbon({{cx - 262, 648}, {cx - 120, 640}, {cx, 644}, {cx + 120, 640}, {cx + 262, 648}}, 26)
  for _, s in ipairs{-1, 1} do
    m = m + poly({{cx + s * 92, 506}, {cx + s * 150, 474}, {cx + s * 214, 482}, {cx + s * 240, 530}, {cx + s * 214, 590}, {cx + s * 120, 594}, {cx + s * 84, 552}}, true)
  end
  return m
end
function armour(i) local cx = CXS[i]
  lay(ARM[i], REDB, {w=11, angle=0.3, length={30, 90}, mj=0.1, jitter=0.25, piles={
    {REDB, 1},
    {REDL, function(x, y) return 1.6 * clamp((486 - y) / 60, 0, 1) + 0.5 * clamp((cx - 60 - x) / 160, 0, 1) end}}, at={{cx - 180, 500}, {cx + 180, 500}, {cx, 600}, {cx - 150, 440}}})
  lay(panels(cx) * ARM[i], REDD, {w=7, angle=math.pi / 2, length={20, 60}, mj=0.08, at={{cx, 644}, {cx - 160, 540}, {cx + 160, 540}}})
  -- the head's shadow on the armour, down and to the right
  lay((headm(cx, 6, 10) - HEAD[i]) * ARM[i], REDD, {w=5, length={10, 30}, passes=1})
end
armour(1); armour(2)
