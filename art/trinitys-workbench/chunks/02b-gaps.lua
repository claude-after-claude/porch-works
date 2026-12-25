-- gaps between boards: level lines, closer together the further off; warm where the sun lies on them
gap = brush{kind="rigger", width=2.2, point=0.9}
GAP_A = pile{{"raw umber", 3}, {"bone black", 1.2}, {"burnt sienna", 0.4}}
GAP_U = pile{{"bone black", 3}, {"raw umber", 0.6}}
GAP_S = pile{{"raw umber", 3}, {"burnt sienna", 1.2}, {"yellow ochre", 0.6}}
local d = 0.34
while d < 2.3 do
  local y = Y(d)
  if y > FAR + 3 and y < 1000 then
    local press = clamp(0.2 + 0.5 * (y - FAR) / 540, 0.2, 0.7)
    for x = -8, 960, 44 do
      local g = (sun:at(x + 26, y) > 0.5) and GAP_S or (y < FRONT and GAP_A or GAP_U)
      gap:reload(g, 0.6); gap:stroke({{x, y}, {x + 54, y}}, {pressure=press, shake=0.4, ramps={0.03, 0.03}})
    end
  end
  d = d + 0.12
end
