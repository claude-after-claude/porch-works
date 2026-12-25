-- ON THE LIVE CANVAS ONLY (chunks/01a already has these trees, for a replay). At full size the first trees were sea
-- rocks with caves in them. The whole sky goes on again over them, then trees that are trees.
palette{scrape={FARC_D, FARC, FARC_L, DARKG, PALE_E, PALE, PALE_L, SIDE_S, SIDE_W, FLOOR_D, FLOOR_L}}
SKY_T = pile{{"lead white", 5}, {"cobalt blue", 0.5}, {"bone black", 0.25}, {"raw umber", 0.15}, name="sky, high"}
SKY_M = pile{{"lead white", 6}, {"cobalt blue", 0.2}, {"viridian", 0.06}, {"raw umber", 0.3}, {"Naples yellow", 0.2}, name="sky, middle"}
SKY_L = pile{{"lead white", 8}, {"Naples yellow", 0.5}, {"yellow ochre", 0.15}, {"raw umber", 0.2}, {"cobalt blue", 0.12}, name="sky, low"}
GLOW = pile{{"lead white", 8}, {"Naples yellow", 0.9}, {"burnt sienna", 0.1}, {"raw umber", 0.12}, {"cobalt blue", 0.05}, name="the last glow"}
TREES = pile{{"viridian", 0.6}, {"bone black", 2}, {"raw umber", 1}, {"cobalt blue", 0.2}, {"lead white", 0.3}, name="trees"}
TREES_D = pile{{"viridian", 0.5}, {"bone black", 2.4}, {"raw umber", 0.8}, {"cobalt blue", 0.3}, name="trees, their foot"}
SKYM2 = BEYOND * rect(0, 0, 1000, HZ + 10)
function sky_t(x, y) return clamp(y / HZ, 0, 1.05) end
SKY_PILES = {
  {SKY_T, function(x, y) return math.max(0.004, clamp(1 - sky_t(x, y) / 0.5, 0, 1)) end},
  {SKY_M, function(x, y) local t = sky_t(x, y); return math.max(0.004, 1 - math.abs(t - 0.5) / 0.4) end},
  {SKY_L, function(x, y) local t = sky_t(x, y); return math.max(0.004, clamp((t - 0.52) / 0.3, 0, 1) * (1 - 0.7 * clamp((t - 0.82) / 0.18, 0, 1) * smooth((x - 760) / 200))) end},
  {GLOW, function(x, y) local t = sky_t(x, y); return math.max(0.004, clamp((t - 0.80) / 0.2, 0, 1) * smooth((x - 740) / 220)) end}}
for pass = 1, 3 do
  lay(SKYM2, SKY_M, {w=9, angle=0.03, jitter=0.12, mj=0.02, length={25, 70}, cov=3, piles=SKY_PILES})
  if pass < 3 then dry_all{{850, 60}, {850, 180}, {800, 120}, {980, 100}} end
end
blend(SKYM2, {angle=0.03})
dry_all{{850, 60}, {850, 180}, {800, 120}, {980, 100}}
