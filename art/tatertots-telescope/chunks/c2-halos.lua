-- The night has four days to dry. Then every steady light warms the dark round it, all from one thinned yellow.
-- The dark ones get nothing; the one that has just come back gets a thin share.
wait(4 * 24 * 60)
glow = pile{{"Indian yellow", 1}, {"yellow ochre", 1.3}, {"lead white", 0.6}, thinner=0.4, name="glow"}
function warm(l, k)
  local s = l.s
  local tool = {kind="filbert", width=math.max(3, 16 * s)}
  work(ellipse(l.x, l.y, 44 * s, 44 * s):soften(20 * s), {hand="glaze", tool=tool, pile=glow, coverage=1.3 * k, clip=true, length={18 * s, 46 * s}})
  work(ellipse(l.x, l.y + 62 * s, 74 * s, 19 * s):soften(12 * s), {hand="glaze", tool=tool, pile=glow, coverage=0.8 * k, clip=true, angle=0, angle_jitter=0.2, length={30 * s, 70 * s}})
end
for _, l in ipairs(lights) do
  if l.kind == "steady" then warm(l, 1) elseif l.kind == "back" then warm(l, 0.45) end
end
