-- THE FRINGE: feathers do not stop at a line. Short ones cross the outline, each in the mix of the place it grows
-- from, many at the hem, fewer down the sides, none at the fold.
clear(); group_mixes(F.plume)
local rnd = noise{seed=78, octaves=1, period=3}
local br = brush{kind="round", width=1.2}; local pr = br:pressure_for(1.2)
for _, T in ipairs({{F.o_black[1], 305}, {F.o_buff[1], 350}}) do
  local pts, hem = T[1], T[2]; local n = #pts
  for i = 1, n do
    local a, b = pts[i], pts[i % n + 1]
    local dx, dy = b[1] - a[1], b[2] - a[2]; local L = math.sqrt(dx * dx + dy * dy)
    if L > 0.01 then
      local tx, ty = dx / L, dy / L
      local nx, ny = ty, -tx
      if inside(pts, a[1] + tx * L * 0.5 + nx * 2, a[2] + ty * L * 0.5 + ny * 2) then nx, ny = -nx, -ny end
      local steps = math.max(1, math.floor(L / 2.2))
      for s = 0, steps - 1 do
        local t = (s + 0.5) / steps; local x, y = a[1] + dx * t, a[2] + dy * t
        local u = rnd:at01(x * 3.1, y * 3.1)
        local rate = (y > hem - 22) and 0.75 or 0.3
        if y > 5 and u < rate then
          local fx, fy = 0.12 * nx, 1.0                                   -- mostly down, a little outward
          local ox, oy = 0.4 * nx + 0.6 * fx, 0.4 * ny + 0.6 * fy
          local len = 2.5 + 6.0 * rnd:at01(x * 1.7 + 40, y * 1.7) ^ 1.5
          local k = gidx(F.plume.fine, x - nx * 3.5, y - ny * 3.5)
          if k >= 0 then
            br:reload(F.plume.P[k + 1], 0.55)
            br:gesture({{x - nx * 2.0, y - ny * 2.0, pr * 0.85}, {x + ox * len * 0.5, y + oy * len * 0.5, pr * 0.55}, {x + ox * len, y + oy * len, pr * 0.14}}, {wobble=0.1})
          end
        end
      end
    end
  end
end
dry_all(PLUME_AT)
