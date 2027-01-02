-- THE TREE'S WOOD, and the two shrubs': trunk and limbs as shapes, dark, their sunward side light; then every twig as
-- one stroke. I don't know what kind of tree it is. Its low branches went when its own shade closed in.
palette{scrape={SUN_A, SUN_B, SUN_C, SUN_D, SH_A, SH_B, SH_C, SH_NEAR, SH_FAR, T_SH, T_SH_B, BLADE_SUN, BLADE_SH}}
WOOD = pile{{"raw umber", 2}, {"bone black", 1.2}, {"lead white", 0.5}, {"burnt sienna", 0.3}, name="wood, turned from the sun"}
WOOD_L = pile{{"lead white", 4}, {"raw umber", 1.2}, {"yellow ochre", 0.8}, {"burnt sienna", 0.3}, name="wood, in the sun"}
TWIG = pile{{"raw umber", 2}, {"lead white", 1.0}, {"burnt sienna", 0.4}, {"bone black", 0.6}, name="a twig"}
woodm = GALL("^yd/plant%d+%-wood")
dry_all({GAT["yd/plant3-shadow"], GAT["yd/sun"], GAT["yd/fence-n"], GAT["ydfar/beyond"]})
lay(woodm, WOOD, {passes=2, w=3, angle=UP, jitter=0.4, length={8, 30}, at={GAT["yd/plant3-wood"]}})
-- the sunward side: the sun is to the right and a little toward us
local litm = nil
for _, pl in ipairs(WOODY) do
  for _, t in ipairs(pl.limbs) do
    local dx, dy = t[3] - t[1], t[4] - t[2]
    local n = math.sqrt(dx * dx + dy * dy)
    if n > 0.5 then
      local nx, ny = -dy / n, dx / n
      if nx * 1 + ny * -0.4 < 0 then nx, ny = -nx, -ny end
      local o = t[5] * 0.3
      local m = ribbon({{t[1] + nx * o, t[2] + ny * o}, {t[3] + nx * o, t[4] + ny * o}}, math.max(1.2, t[5] * 0.42))
      litm = litm and (litm + m) or m
    end
  end
end
lay(litm * woodm, WOOD_L, {passes=2, w=2, angle=UP, jitter=0.4, length={8, 30}, at={GAT["yd/plant3-wood"]}})
-- the twigs
local tw = brush{kind="round", width=3, point=1}
local k = 0
for _, pl in ipairs(WOODY) do
  for _, t in ipairs(pl.twigs) do
    if k % 4 == 0 then tw:reload(TWIG, 0.8) end
    k = k + 1
    local p = tw:pressure_for(math.max(0.9, t[5]))
    tw:gesture({{t[1], t[2], p}, {(t[1] + t[3]) / 2, (t[2] + t[4]) / 2, p * 0.85}, {t[3], t[4], p * 0.5}}, {})
  end
end
