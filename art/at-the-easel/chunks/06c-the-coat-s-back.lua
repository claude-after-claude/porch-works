-- the little forms of its back, each in the big form's own tone a step down or up where it lies: the half belt, the
-- vent in the skirt, the seam down the middle, two folds. Strokes, not shapes.
clear(); dry_all(AT["coat"])
local CK = {}
local function coat_pile(t)
  local q = math.floor(clamp(t, 0, 1) * 16 + 0.5) / 16
  if not CK[q] then CK[q] = ladder("coat3", q, "the coat's back") end
  return CK[q]
end
local function tone_at(x, y)
  local k = 1
  for i = 2, #MS["coat"] do if MS["coat"][i]:at(x, y) > 0.5 then k = i end end
  return TT["coat"][k]
end
-- a line laid in n pieces, each in the tone under it moved by dt (a share of that tone if dt < 0, added if dt > 0)
local function accent(l, w, dt, n, opt)
  opt = opt or {}
  for k = 0, n - 1 do
    local a, b = k / n, (k + 1.05) / n
    local x0, y0 = l[1] + (l[3] - l[1]) * a + (opt.dx or 0), l[2] + (l[4] - l[2]) * a + (opt.dy or 0)
    local x1, y1 = l[1] + (l[3] - l[1]) * b + (opt.dx or 0), l[2] + (l[4] - l[2]) * b + (opt.dy or 0)
    local t = tone_at((x0 + x1) / 2, (y0 + y1) / 2)
    local tt = dt < 0 and t * (1 + dt) or t + dt
    strokes({{{x0, y0}, {(x0 + x1) / 2, (y0 + y1) / 2}, {x1, y1}}}, coat_pile(tt), w, {clip=MS["coat"][1], wobble=opt.wobble or 0.4, load=opt.load or 0.7})
  end
end
local CL = COAT_LINES
accent(CL[1], 2.4, 0.10, 2)                       -- the half belt takes a little light on its top
accent(CL[1], 1.0, -0.6, 2, {dy=2.3})             -- and has a dark under it
accent(CL[2], 1.5, -0.7, 3, {wobble=0.2})         -- the vent
accent(CL[3], 0.8, -0.45, 3, {load=0.5})          -- the seam
accent(CL[4], 1.8, -0.45, 3, {load=0.5, wobble=0.7})
accent(CL[5], 1.8, -0.45, 3, {load=0.5, wobble=0.7})
