-- THE FRINGE: plumage does not stop at a line. Single hairs cross its edge wherever it meets the paper, each in the
-- mix of the plumage it grows from, leaning the way the plumes hang.
clear()
local Z = F.plume; local FP = zmixes("plume"); local flow = FLOWZ(Z)
local rnd = noise{seed=91, octaves=1, period=3}
local br = brush{kind="round", width=1.2}; local pr = br:pressure_for(1.2)
for _, q in ipairs(F.fringe) do
  local x, y, nx, ny = q[1], q[2], q[3], q[4]
  local f = flow(x - nx * 3, y - ny * 3); local fx, fy = math.cos(f), math.sin(f)
  if fx * nx + fy * ny < 0 then fx, fy = -fx, -fy end
  local ox, oy = 0.3 * nx + 0.7 * fx, 0.3 * ny + 0.7 * fy
  local len = 4 + 15 * rnd:at01(x * 1.7 + 40, y * 1.7) ^ 1.6
  if q[5] == 1 then len = 9 + 24 * rnd:at01(x * 1.7 + 40, y * 1.7) ^ 1.3 end      -- where the photograph stopped: longer, looser
  local k = zidx(Z, Z.fine, x - nx * 3.5, y - ny * 3.5)
  if k >= 0 and y + oy * len < 699 then
    br:reload(FP[k + 1], 0.55)
    br:gesture({{x - nx * 2.0, y - ny * 2.0, pr * 0.85}, {x + ox * len * 0.5, y + oy * len * 0.5, pr * 0.55}, {x + ox * len, y + oy * len, pr * 0.14}}, {wobble=0.1})
  end
end
dry_all(ZAT.plume)
