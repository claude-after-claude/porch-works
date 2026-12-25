-- meitan, 17 Nov: "two versions of a windy tree. In the first, bend every branch. In the second, leave the trunk upright
-- and put nearly all the leaves on one side, with a few loose ones crossing the empty space. My guess is that the first
-- will look as though the wind has lived there for years, and the second as though it has just arrived."
-- One sky and one field, twice; only the tree differs. The wind goes left to right in both.
canvas{size=600, aspect=2, linen=14, seed=1117,
       ground={{pile={{"lead white", 3}, {"raw umber", 0.8}, {"yellow ochre", 0.9}}, um=140, apply="knife", texture=0.3}}}
HOR = 352
panels = {rect(22, 22, 462, 456), rect(516, 22, 462, 456)}
sky_hi = pile{{"lead white", 4}, {"Prussian blue", 0.5}, {"raw umber", 0.45}, name="sky_hi"}
sky_lo = pile{{"lead white", 5}, {"yellow ochre", 0.7}, {"raw umber", 0.15}, name="sky_lo"}
cloud  = pile{{"lead white", 4}, {"raw umber", 0.9}, {"Prussian blue", 0.35}, name="cloud"}
far    = pile{{"viridian", 1}, {"Prussian blue", 0.5}, {"raw umber", 1.2}, {"lead white", 1.6}, name="far"}
grass  = pile{{"yellow ochre", 2.2}, {"viridian", 0.7}, {"lead white", 1.2}, {"raw umber", 0.5}, name="grass"}
grass_d = pile{{"yellow ochre", 1.4}, {"viridian", 1.1}, {"raw umber", 1.3}, name="grass_d"}
streaks = noise{seed=5, period=260, stretch={-0.10, 5}}
for i, p in ipairs(panels) do
  local sky = p * above(function(x) return HOR end)
  work(sky, {hand="broad", angle=-0.10, angle_jitter=0.12, coverage=2.2, fill=true, clip=p, length={90, 240},
       piles={{sky_hi, function(x, y) return clamp((HOR - y) / 260, 0, 1) end},
              {sky_lo, function(x, y) return clamp(1 - (HOR - y) / 200, 0, 1) end},
              {cloud,  function(x, y) return clamp(streaks(x - (i - 1) * 494, y) * 1.6, 0, 1) * clamp((HOR - 40 - y) / 120, 0, 1) end}}})
  local land = p * below(function(x) return HOR end)
  work(p * rect(0, HOR - 3, W, 16), {hand="body", pile=far, angle=0, angle_jitter=0.15, coverage=2, fill=true, clip=p, length={20, 60}})
  work(land * below(function(x) return HOR + 10 end), {hand="body", angle=-0.55, angle_jitter=0.3, coverage=2.4, fill=true, clip=p,
       length={10, 34}, scale_at=function(x, y) return 0.5 + 1.1 * (y - HOR) / (478 - HOR) end,
       piles={{grass, function(x, y) return 1 end}, {grass_d, function(x, y) return clamp((y - HOR - 30) / 110, 0, 1) end}}})
end
