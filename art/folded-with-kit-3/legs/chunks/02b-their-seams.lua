-- Kit's thin cream line, on down each leg and over its joint: light over dark, so twice, each time on dry paint.
-- Kit's is two or three px wide; my first was five, with a gap wherever one piece ended and the next began.
clear()
local hl = mix("hl")
for pass = 1, 2 do
  for _, g in ipairs(LEGS) do
    local y = -2
    while y < g.top - 2 do
      local e = math.min(y + 44, g.top)
      local pts = {}
      for k = 0, 4 do local yy = y + (e + 3 - y) * k / 4; pts[#pts + 1] = {leg_mid(g, yy) + g.seam * leg_half(g, yy) / g.h, yy} end
      line(pts, hl, 1.2, {load=0.75, ends=1.0, wobble=0.03})
      y = e
    end
  end
  dry_all({{228, 100}, {222, 300}, {446, 100}, {440, 300}})
end
