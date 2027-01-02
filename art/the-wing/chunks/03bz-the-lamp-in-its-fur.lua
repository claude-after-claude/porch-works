-- THE LAMP IN ITS FUR: the lamp is behind the cat and a little above, so every edge of it that faces up the canvas
-- is fur with light coming through. Three coats of single hairs, each on dry paint: ember where the edge only half
-- faces the lamp, orange, then gold along the top of the head, the ears and the shoulders. Broken, never a line.
clear()
local R3, R2, R1 = mix("rim3"), mix("rim2"), mix("rim1")
local rnd = noise{seed=43, octaves=1, period=3}
local br = brush{kind="round", width=1.2}; local pr = br:pressure_for(1.2)
local function coat(p, lo, rate, l0, l1, seed, back)
  for _, q in ipairs(RIM) do
    local x, y, nx, ny, tx, ty, up = q[1], q[2], q[3], q[4], q[5], q[6], q[7]
    if up > lo and rnd:at01(x * 3.3 + seed, y * 3.3) < rate * (0.45 + 0.55 * up) then
      local lean = (rnd:at01(x * 2.1, y * 2.1 + seed) - 0.5) * 0.9
      local ox, oy = nx + lean * tx, ny + lean * ty
      local len = l0 + (l1 - l0) * rnd:at01(x * 1.7 + 40 + seed, y * 1.7) ^ 1.6 * (0.5 + 0.5 * up)
      br:reload(p, 0.5)
      br:gesture({{x - nx * back, y - ny * back, pr * 0.8}, {x + ox * len * 0.5, y + oy * len * 0.5, pr * 0.5}, {x + ox * len, y + oy * len, pr * 0.12}}, {wobble=0.1})
    end
  end
  dry_all(F.at.cat)
end
coat(R3, 0.22, 0.75, 1.5, 4.0, 0, 2.2)
coat(R2, 0.40, 0.70, 2.0, 6.0, 17, 1.6)
coat(R1, 0.62, 0.70, 2.4, 6.2, 31, 0.9)
