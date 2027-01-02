KEEP = nil
palette{scrape={MESAL, MESAL2, MESAS, MESAG, TOWL, TOWS, BLK, BLKL, SHAD, GND}}
-- THE TWO, painted by one set of instructions run twice. No neck: hard plates, blocky, with a straight top edge.
-- Seen a little from above, each shoulder block shows its top face (a band, the brightest) and its front face;
-- every face is brighter orange-red along its edges and darker red in a panel set into it.
EDGE = pile{{"vermilion", 2}, {"chrome yellow", 0.3}, {"yellow ochre", 1}, {"lead white", 0.6}, name="armour, edges, orange-red"}
REDB = pile{{"vermilion", 2}, {"burnt sienna", 1}, {"lead white", 0.3}, name="armour red"}
REDD = pile{{"vermilion", 0.8}, {"burnt sienna", 2}, {"bone black", 0.35}, name="armour, dark panels"}
function cham(x0, y0, x1, y1, c) return poly{{x0 + c, y0}, {x1 - c, y0}, {x1, y0 + c}, {x1, y1 - c}, {x1 - c, y1}, {x0 + c, y1}, {x0, y1 - c}, {x0, y0 + c}} end
function slab(cx, s, y0, y1, c)      -- a panel on a shoulder's front, its top and bottom parallel to the block's top edge
  local xi, xo = cx + s * 68, cx + s * 250
  return poly{{xi, y0 + c}, {xi + s * c, y0}, {xo - s * c, y0 + 11}, {xo, y0 + 11 + c}, {xo, y1 + 11 - c}, {xo - s * c, y1 + 11}, {xi + s * c, y1}, {xi, y1 - c}}
end
function panels(cx)
  local m = cham(cx - 42, 488, cx + 42, 700, 9)                                    -- the chest block
  for _, s in ipairs{-1, 1} do m = m + slab(cx, s, 462, 572, 11) + slab(cx, s, 586, 700, 9) end
  return m
end
function tops(cx)                                                                   -- the top faces: a band under each straight edge
  return poly{{cx - 262, 432}, {cx - 70, 420}, {cx - 64, 446}, {cx - 262, 458}} + poly{{cx + 262, 432}, {cx + 70, 420}, {cx + 64, 446}, {cx + 262, 458}}
end
function armour(i) local cx = CXS[i]
  local AT = {{cx - 180, 540}, {cx + 180, 540}, {cx, 600}, {cx - 150, 440}, {cx + 150, 440}}
  lay(ARM[i], EDGE, {w=9, angle=0, length={30, 90}, mj=0.06, jitter=0.06, at=AT})
  lay(ARM[i] - tops(cx), REDB, {w=9, angle=math.pi / 2, length={30, 80}, mj=0.08, jitter=0.06, passes=1, cov=1.6})
  dry_all(AT)
  lay(panels(cx) * ARM[i], REDD, {w=7, angle=math.pi / 2, length={20, 60}, mj=0.08, jitter=0.05, at={{cx, 560}, {cx - 160, 540}, {cx + 160, 540}, {cx - 160, 620}}})
  -- the head's shadow on the plates, down and to the right
  lay((headm(cx, 6, 10) - HEAD[i]) * ARM[i], REDD, {w=5, length={10, 30}, passes=1})
end
armour(1); armour(2)
