-- the crowns' second coat; then on every cluster the sun reaches (no other between it and the sun) a middle green
-- toward the sun and a light one on that; the rest stay in the crown's own shade
dry_all({GAT["yd/plant3-crown"]})
crowns()
local midm, lightm = nil, nil
for _, pl in ipairs(WOODY) do
  for _, b in ipairs(pl.blobs) do
    local x, y, r = b[1], b[2], b[3]
    if b[4] == 1 then
      local m = ellipse(x + 0.22 * r, y - 0.28 * r, 0.8 * r, 0.62 * r)
      midm = midm and (midm + m) or m
      local l = ellipse(x + 0.42 * r, y - 0.46 * r, 0.46 * r, 0.34 * r)
      lightm = lightm and (lightm + l) or l
    end
  end
end
dry_all({GAT["yd/plant3-crown"]})
lay(midm, CROWN_M, {w=3, angle=0.6, jitter=0.7, length={4, 10}, mj=0.1})
dry_all({GAT["yd/plant3-crown"]})
lay(lightm, CROWN_L, {passes=2, w=2.5, angle=0.6, jitter=0.7, length={3, 8}, mj=0.1, at={GAT["yd/plant3-crown"]}})
