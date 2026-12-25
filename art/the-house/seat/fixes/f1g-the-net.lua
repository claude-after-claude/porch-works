dry_all({P(0, 2.5, 1.0), P(0, 1.5, 0.75), P(0, 0.9, 0.7), P(0, 3.1, 0.7)})
local cells = worley{seed=5, period=34, jitter=0.9}
local thick = noise{seed=11, period=120, octaves=2}
local gaps = noise{seed=23, period=70, octaves=2}
netm = (mask(function(x, y)
  if y < WIN_TOP or y > WIN_SILL + 4 then return 0 end
  if gaps:at01(x, y) < 0.3 then return 0 end
  local _, _, e = cells:at(x, y * 1.9)
  return e < (0.022 + 0.07 * thick:at01(x, y) ^ 1.5) and 1 or 0 end) * sea_floor):soften(1.2)
lay(netm, SAND_L, {passes=2, w=2, angle=0, jitter=0.8, length={6, 18}, piles={{SAND_L, 1}, {TIP, 0.9}}, at={P(0, 1.2, 0.72), P(0, 2.8, 0.72)}})
netm = nil
