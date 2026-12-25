-- THE WALL, at night: one dark plane, two close mixes in a slow field, no light on it: the door shines away from it.
-- In four strips, left to right, so that no step is long.
clear()
function wall_piles()
  local f = function(x, y) return 0.5 + 0.5 * math.sin(x * 0.012 + 1.3) * math.cos(y * 0.015 + 0.4) end
  return {{W0, function(x, y) return 0.35 + 0.65 * f(x, y) end}, {W1, function(x, y) return (1 - f(x, y)) * 0.8 end}}
end
WALL_AT = {{120, 120}, {300, 300}, {480, 30}, {700, 140}, {880, 100}, {660, 520}}
WOPT = {w=15, angle=UP, jitter=0.3, length={12, 32}, mj=0.02, piles=wall_piles(), at=WALL_AT}
lay(WALL * rect(0, 0, 252, 800), W0, WOPT)
