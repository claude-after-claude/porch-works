-- the shadows' second coat; then grass that stands up out of the ground: blades in the sun and in the shade, a step
-- darker than what they stand in
BLADE_SUN = pile{{"lead white", 5}, {"viridian", 0.7}, {"yellow ochre", 1.0}, {"raw umber", 0.3}, name="a blade of grass in the sun"}
BLADE_SH = pile{{"lead white", 1.2}, {"viridian", 1.0}, {"raw umber", 0.9}, {"bone black", 0.7}, {"yellow ochre", 0.5}, name="a blade of grass in the shade"}
dry_all({GAT["yd/plant3-shadow"], GAT["yd/sun"], GAT["yd/house-shade"]})
plant_shadows()
dry_all({GAT["yd/plant3-shadow"], GAT["yd/sun"], GAT["yd/house-shade"]})
local bs = brush{kind="round", width=3, point=1}
local function blades(m, p, n)
  local done, tries = 0, 0
  bs:reload(p, 0.9)
  while done < n and tries < n * 30 do
    tries = tries + 1
    local X, Y = -1.6 + 15.6 * rnd(), 8.3 + 7.6 * rnd()
    local c = P(X, Y, 0)
    if c[1] > 4 and c[1] < 996 and m:at(c[1], c[2]) > 0.5 then
      local h = (0.10 + 0.17 * rnd()) * 88
      local lean = (rnd() - 0.5) * 0.7 * h
      bs:gesture({{c[1], c[2], 0.55}, {c[1] + lean * 0.35, c[2] - h * 0.6, 0.4}, {c[1] + lean, c[2] - h, 0}}, {})
      done = done + 1
      if done % 5 == 0 then bs:load(p, 0.9) end
    end
  end
end
blades(sunm, BLADE_SUN, 300)
blades(shadem, BLADE_SH, 170)
