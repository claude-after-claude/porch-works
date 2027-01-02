-- THE PORCH CAT. The original made it on the first day: "it was here when you arrived / it will be here when you
-- leave... it sits / and that is enough". It has no name. It sits at the foot of the ladder in the light, looking up
-- the way the sitter went, so we see its face. Dark, with the day along the top of it.
palette{scrape={BEAM, BEAM_D, LIP, LAD_L, LAD_M}}
CAT = pile{{"bone black", 2}, {"raw umber", 1.8}, {"lead white", 0.5}, {"burnt sienna", 0.2}, name="the cat"}
CAT_L = pile{{"lead white", 3.2}, {"raw umber", 1.3}, {"yellow ochre", 0.6}, {"bone black", 0.2}, name="the cat, where the day is on it"}
CAT_SH = blend_pile({{"raw umber", 2}, {"bone black", 1.6}, {"lead white", 0.6}}, {{"lead white", 5}, {"yellow ochre", 1.2}, {"raw umber", 0.8}, {"burnt sienna", 0.2}}, 0.45, "the cat's shadow")
EYE = pile{{"lead white", 4}, {"chrome yellow", 0.6}, {"viridian", 0.3}, name="the cat's eyes"}
local CX, CY = 6.95, 1.72
local catm = G("cellar/cat-body", "cellar/cat-head", "cellar/cat-ear0", "cellar/cat-ear1", "cellar/cat-tail")
local at = {GAT["cellar/cat-body"]}
dry_all({GAT["cellar/floor"]})
lay(G("cellar/cat-shadow"):soften(5) * G("cellar/floor", "cellar/hatch-light", "cellar/cat-shadow"), CAT_SH, {w=3, angle=0, jitter=0.5, length={6, 16}})
dry_all({P(CX + 0.2, CY - 0.03, ZB)})
lay(catm, CAT, {passes=2, w=2.5, angle=UP, jitter=0.5, length={5, 14}, at=at})
-- the day on the top of its head and its ears: the light comes from above and a little from our side
local function arc(cy, cz, ry, rz, a0, a1, n)
  local pts = {}
  for i = 0, n do local a = a0 + (a1 - a0) * i / n; pts[#pts + 1] = P(CX + 0.012, cy + ry * math.cos(a), cz + rz * math.sin(a)) end
  return pts
end
local rim = ribbon(arc(CY, ZB + 0.46, 0.092, 0.078, 0.5, 2.64, 10), 1.5)                           -- over the head (on the shoulders it was two sleeves)
  + ribbon({P(CX + 0.012, CY - 0.09, ZB + 0.5), P(CX + 0.012, CY - 0.08, ZB + 0.59)}, 1.3)
  + ribbon({P(CX + 0.012, CY + 0.09, ZB + 0.5), P(CX + 0.012, CY + 0.08, ZB + 0.59)}, 1.3)
lay(rim * catm, CAT_L, {passes=2, w=1.5, angle=0, jitter=0.6, length={4, 10}, at=at})
-- its eyes, turned up to the hatch
local e0, e1 = P(CX + 0.012, CY - 0.036, ZB + 0.475), P(CX + 0.012, CY + 0.036, ZB + 0.475)
lay(ellipse(e0[1], e0[2], 1.15, 0.95) + ellipse(e1[1], e1[2], 1.15, 0.95), EYE, {passes=2, w=1, angle=0, length={2, 4}, at=at})
