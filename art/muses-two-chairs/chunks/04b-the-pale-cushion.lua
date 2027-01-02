-- THE NEAR CUSHION has cooled, and the dew is on it. Its top has taken the sky: pale, cool, and plump, because
-- nobody has been in it. Only along its border, where the cloth turns down, does the ochre come back.
palette{scrape={WALL_D, WALL_M, FLOOR_M}}
PALE_E = pile{{"lead white", 2.6}, {"yellow ochre", 0.4}, {"cobalt blue", 0.2}, {"bone black", 1.1}, {"raw umber", 0.5}, name="pale cushion, its border"}  -- about 92,90,92
PALE = pile{{"lead white", 5}, {"yellow ochre", 0.3}, {"cobalt blue", 0.2}, {"bone black", 0.5}, {"raw umber", 0.2}, name="pale cushion"}               -- 124,126,133
PALE_L = pile{{"lead white", 7}, {"yellow ochre", 0.25}, {"cobalt blue", 0.2}, {"bone black", 0.3}, {"raw umber", 0.15}, name="pale cushion, its crown"}  -- 141,146,155
do
  local C = CUSHION_NEAR
  local round, top, west, south = cushion_masks("near")
  lay(south, SIDE_S, {w=3, angle=0.1, jitter=0.2, length={10, 40}, cov=3})
  lay(west, SIDE_W, {w=3, angle=0.5, jitter=0.2, length={10, 40}, cov=3})
  local function tone(px, py)
    local u, v = on_cushion(C, px, py)
    return clamp(0.05 + 0.60 * smooth(edge_in(u, v) / 0.09) + 0.35 * smooth(edge_in(u, v) / 0.34), 0, 1) end
  local mid = PW(C.cx, C.cy, C.z)
  for pass = 1, 3 do
    work(top, {hand="body", tool={kind="filbert", width=5, lay=1.9}, piles=piles3(PALE_E, PALE, PALE_L, tone), pile=PALE, coverage=2.6, clip=true, angle=floor_angle, angle_jitter=0.5, length={10, 34}, mix_jitter=0.012, fill=true})
    if pass < 3 then dry_all{{mid[1], mid[2]}} end
  end
  blend(top:shrink(2), {angle=floor_angle})
  dry_all{{mid[1], mid[2]}}
end
