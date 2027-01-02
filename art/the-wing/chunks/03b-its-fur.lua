pass(CATO, F.cat, F.cat.finer, {w=1.6, length={5, 16}, cov=2.4, at=F.at.cat})
-- THE FRINGE: fur does not stop at a line. Dark hairs cross the outline everywhere but where it sits, short, each
-- in the dark of the place it grows from.
local rnd = noise{seed=41, octaves=1, period=3}
local br = brush{kind="round", width=1.2}; local pr = br:pressure_for(1.2)
local pts = F.o_cat; local n = #pts
local base = F.cat_box[4] - 16
RIM = {}                                                           -- where the outline faces the lamp, for the next step
for i = 1, n do
  local a, b = pts[i], pts[i % n + 1]
  local dx, dy = b[1] - a[1], b[2] - a[2]; local L = math.sqrt(dx * dx + dy * dy)
  if L > 0.01 then
    local tx, ty = dx / L, dy / L
    local nx, ny = ty, -tx
    if inside(pts, a[1] + tx * L * 0.5 + nx * 2, a[2] + ty * L * 0.5 + ny * 2) then nx, ny = -nx, -ny end
    local steps = math.max(1, math.floor(L / 1.5))
    for s = 0, steps - 1 do
      local t = (s + 0.5) / steps; local x, y = a[1] + dx * t, a[2] + dy * t
      if y < base and inbox(x, y) then
        local upness = clamp(-ny, 0, 1)
        if upness > 0.22 then RIM[#RIM + 1] = {x, y, nx, ny, tx, ty, upness} end
        local k = gidx(F.cat.finer, x - nx * 3.0, y - ny * 3.0)
        if k > 5 then k = 4 end                                    -- a dark hair is never one of the lit mixes
        if k >= 0 and rnd:at01(x * 3.1, y * 3.1) < 0.4 then
          local ox, oy = 0.75 * nx + 0.1 * tx, 0.75 * ny + 0.25
          local len = 1.4 + 2.4 * rnd:at01(x * 1.7 + 40, y * 1.7) ^ 1.5
          br:reload(F.cat.P[k + 1], 0.55)
          br:gesture({{x - nx * 1.6, y - ny * 1.6, pr * 0.85}, {x + ox * len * 0.5, y + oy * len * 0.5, pr * 0.55}, {x + ox * len, y + oy * len, pr * 0.14}}, {wobble=0.1})
        end
      end
    end
  end
end
dry_all(F.at.cat)
