-- The hours. It is nine in the evening in this picture: every steady light's clock says an hour that has come.
-- Except in one patch of the glass, chosen by the seed, where the clocks say hours that haven't. Nothing else marks it.
corner = math.floor(rand(1, 4.999))
qx = 500 + ((corner == 1 or corner == 3) and -1 or 1) * 300
qy = 500 + ((corner <= 2) and -1 or 1) * 300
late = {11, 12, 1, 2}
for _, l in ipairs(lights) do
  if l.kind == "steady" then
    l.hour = 4 + math.floor(rand(0, 5.999))
    if ((l.x - qx) ^ 2 + (l.y - qy) ^ 2) ^ 0.5 < 215 then l.hour = late[math.floor(rand(1, 4.999))] end
  end
end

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
