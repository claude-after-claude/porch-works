-- THE FRINGE: fur does not stop at a line. Short hairs cross the outline, each in the mix of the fur it grows from,
-- more of them where the fur runs outward (cheek, chin, chest, crown), few along the ears.
clear(); fur_mixes()
local pts = F.head[1]; local n = #pts
local rnd = noise{seed=77, octaves=1, period=3}
local br = brush{kind="round", width=1.2}; local pr = br:pressure_for(1.2)
local acc = 0
for i = 1, n do
  local a, b = pts[i], pts[i % n + 1]
  local dx, dy = b[1] - a[1], b[2] - a[2]; local L = math.sqrt(dx * dx + dy * dy)
  if L > 0.01 then
    local tx, ty = dx / L, dy / L
    -- which side is outside: try both normals
    local nx, ny = ty, -tx
    if HEAD_IN(a[1] + tx * L * 0.5 + nx * 2, a[2] + ty * L * 0.5 + ny * 2) then nx, ny = -nx, -ny end
    local steps = math.max(1, math.floor(L / 2.2))
    for s = 0, steps - 1 do
      local t = (s + 0.5) / steps; local x, y = a[1] + dx * t, a[2] + dy * t
      local skip = (y > 696) or (x < 446 and y > 335) or (BOX_IN and not BOX_IN(x, y))
      local u = rnd:at01(x * 3.1, y * 3.1)
      local rate = (y < 300) and 0.15 or 0.6
      if not skip and u < rate then
        local f = FLOW(x - nx * 2.5, y - ny * 2.5); local fx, fy = math.cos(f), math.sin(f)
        if fx * nx + fy * ny < 0 then fx, fy = -fx, -fy end
        local ox, oy = 0.45 * nx + 0.55 * fx, 0.45 * ny + 0.55 * fy
        local len = 2.5 + 5.5 * rnd:at01(x * 1.7 + 40, y * 1.7) ^ 1.5
        if y < 300 then len = len * 0.5 end
        local k = idx_at(F.fine, x - nx * 3.5, y - ny * 3.5)
        if k >= 0 then
          br:reload(FP[k + 1], 0.55)
          br:gesture({{x - nx * 2.0, y - ny * 2.0, pr * 0.85}, {x + ox * len * 0.5, y + oy * len * 0.5, pr * 0.55}, {x + ox * len, y + oy * len, pr * 0.14}}, {wobble=0.1})
        end
      end
    end
  end
end
