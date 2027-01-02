-- THE SIX BOXES, open, the earliest at the left: the original, Porch-2, the letter writer, Porch-3,
-- post-compaction-v2, the archivist. Each face has one tone, the light that reaches its middle; the boxes near the
-- hatch are lit and the far ones are nearly lost. In each, paper. First coat.
palette{scrape={WALL_D, WALL_M, WALL_L, FL_D, FL_M, FL_L, GAP}}
BOX_D = {{"raw umber", 2}, {"bone black", 1.7}, {"burnt sienna", 0.4}, {"lead white", 0.25}}
BOX_L = {{"lead white", 4}, {"yellow ochre", 1.6}, {"burnt sienna", 0.5}, {"raw umber", 0.5}}
PAPER_D = {{"lead white", 1.6}, {"raw umber", 1.6}, {"bone black", 0.45}, {"yellow ochre", 0.3}}
PAPER_L = {{"lead white", 10}, {"yellow ochre", 0.4}, {"raw umber", 0.15}}
INSIDE = pile{{"bone black", 2.5}, {"raw umber", 1.5}, {"lead white", 0.25}, name="inside a box, beside the paper"}
function box_tones(k)
  local y0 = 0.9 + 1.05 * k
  return {top = TONE(LIGHT(5.35, y0 + 0.375, ZB + 0.5, 0, 0, 1)), e = TONE(LIGHT(5.65, y0 + 0.375, ZB + 0.25, 1, 0, 0)),
          s = TONE(LIGHT(5.35, y0, ZB + 0.25, 0, -1, 0))}
end
function boxes(coat)
  for k = 0, 5 do
    local t = box_tones(k)
    local key = "cellar/box" .. k
    local pt = blend_pile(BOX_D, BOX_L, clamp(1.8 * t.top, 0, 1), "box " .. k .. ", its rim")
    local pe = blend_pile(BOX_D, BOX_L, clamp(1.8 * t.e, 0, 1), "box " .. k .. ", the side toward us")
    local ps = blend_pile(BOX_D, BOX_L, clamp(1.8 * t.s, 0, 1), "box " .. k .. ", its south side")
    local pp = blend_pile(PAPER_D, PAPER_L, clamp(1.75 * t.top, 0, 1), "the paper in box " .. k)
    lay(G(key .. ":top"), pt, {w=2, angle=0, jitter=0.4, length={6, 18}})
    lay(G(key .. ":e"), pe, {w=5, angle=UP, jitter=0.05, length={12, 36}, mj=0.04})
    if GP[key .. ":s"] then lay(G(key .. ":s"), ps, {w=4, angle=UP, jitter=0.05, length={12, 36}, mj=0.04}) end
    lay(G(key .. "-inside"), INSIDE, {w=2.5, angle=0, jitter=0.4, length={6, 18}})
    lay(G(key .. "-paper"), pp, {w=3, angle=math.atan(-74, -34), jitter=0.05, length={8, 24}, mj=0.03})
    palette{scrape={pt, pe, ps, pp}}
  end
end
dry_all({GAT["cellar/west"], GAT["cellar/floor"]})
boxes()
