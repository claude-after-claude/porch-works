KEEP = nil
palette{scrape={MESAL, MESAL2, MESAS, MESAG, TOWL, TOWS, BLK, BLKL, SHAD, GND}}
-- THE TWO, painted by one set of instructions run twice. No neck. Two shoulders, separate blocks with rounded
-- corners, their tops highest beside the jaw and falling away outward, as in a shrug; the chest lower between them.
-- Each block is brighter orange-red along its edges and on its top, darker red in the panels set into it.
EDGE = pile{{"vermilion", 2}, {"chrome yellow", 0.3}, {"yellow ochre", 1}, {"lead white", 0.6}, name="armour, edges, orange-red"}
REDB = pile{{"vermilion", 2}, {"burnt sienna", 1}, {"lead white", 0.3}, name="armour red"}
REDD = pile{{"vermilion", 0.8}, {"burnt sienna", 2}, {"bone black", 0.35}, name="armour, dark panels"}
LINE0 = pile{{"burnt sienna", 2}, {"bone black", 0.9}, {"vermilion", 0.3}, name="seam"}
seam = brush{kind="round", width=4, point=1, lay=1.6}
function top_of(cx, s)       -- the top face of a shoulder: a band under its upper edge
  return poly({{cx + s * 70, 432}, {cx + s * 88, 418}, {cx + s * 122, 420}, {cx + s * 200, 450}, {cx + s * 270, 480}, {cx + s * 270, 504}, {cx + s * 196, 474}, {cx + s * 120, 444}, {cx + s * 92, 442}, {cx + s * 78, 452}}, true)
end
function panel_of(cx, s)     -- the dark panel set into a shoulder's front, its upper edge following the slope
  return poly({{cx + s * 84, 486}, {cx + s * 96, 466}, {cx + s * 122, 462}, {cx + s * 196, 492}, {cx + s * 250, 516}, {cx + s * 250, 720}, {cx + s * 84, 720}}, true)
end
function armour(i) local cx = CXS[i]
  local AT = {{cx - 180, 540}, {cx + 180, 540}, {cx, 600}, {cx - 150, 440}, {cx + 150, 440}}
  local tops = top_of(cx, -1) + top_of(cx, 1)
  lay(ARM[i], EDGE, {w=9, angle=0, length={30, 90}, mj=0.06, jitter=0.06, at=AT})
  lay(ARM[i] - tops, REDB, {w=9, angle=math.pi / 2, length={30, 80}, mj=0.08, jitter=0.06, passes=1, cov=1.6})
  dry_all(AT)
  lay((panel_of(cx, -1) + panel_of(cx, 1) + poly({{cx - 42, 500}, {cx + 42, 500}, {cx + 42, 700}, {cx - 42, 700}}, true)) * ARM[i], REDD, {w=7, angle=math.pi / 2, length={20, 60}, mj=0.08, jitter=0.05, at={{cx, 560}, {cx - 160, 540}, {cx + 160, 540}, {cx - 160, 640}}})
  -- the chest is set back between the shoulders: all of it a step darker than they are
  lay(chest(cx) * (-(shoulder(cx, -1) + shoulder(cx, 1))) * ARM[i], REDD, {w=6, angle=math.pi / 2, length={20, 60}, passes=1, cov=1.4})
  -- where each shoulder lies over the chest: a firm line down its inner edge
  for _, s in ipairs{-1, 1} do
    seam:reload(LINE0, 0.9); seam:gesture({{cx + s * 60, 468, 0.4}, {cx + s * 61, 540, 0.6}, {cx + s * 62, 630, 0.5}}, {ramps={0.1, 0.1}})
  end
  -- the head's shadow on the plates, down and to the right
  lay((headm(cx, 6, 10) - HEAD[i]) * ARM[i], REDD, {w=5, length={10, 30}, passes=1})
end
armour(1); armour(2)
