-- the laps
function lapb(w) return brush{kind="round", width=w, lay=1.0} end
local LB = {}
for k = 1, 40 do
  local Z = k * BOARD
  local a, b = PW(0, 0.9, Z), PW(0, YEND, Z)
  if Z < 5 and SC(0, 0.9, Z) > 0 then
    -- from the far end back toward me, in pieces, as far as the canvas goes
    local dx, dy = a[1] - b[1], a[2] - b[2]; local n = math.sqrt(dx * dx + dy * dy); dx, dy = dx / n, dy / n
    local s = 0
    while s < 2400 do
      local x0, y0 = b[1] + dx * s, b[2] + dy * s
      local x1, y1 = b[1] + dx * (s + 60), b[2] + dy * (s + 60)
      if x1 < -40 or y0 > H + 40 or y1 < -40 then break end
      local Y0 = on_wall(clamp(x0, 1, 999), clamp(y0, 1, H - 1))
      local w = clamp(SC(0, math.min(Y0, YEND), Z) * 0.011, 0.8, 4.0)
      local wk = math.floor(w * 2 + 0.5) / 2; LB[wk] = LB[wk] or lapb(wk); LB[wk]:reload(LAP, 0.8); LB[wk]:stroke({{x0, y0}, {x1 + dx * 3, y1 + dy * 3}}, {clip=WALL, pressure=0.45, ramps={0.0, 0.0}})
      s = s + 60
    end
  end
end
dry_all{{200, 300}, {500, 300}}
