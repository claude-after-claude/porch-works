-- Clément, looking at the picture (28 Nov): "The pen is also on top of the hand instead of between finger." I had
-- painted the barrel last, over everything. A pen is held UNDER the index finger and the thumb's tip: from where I
-- sit it shows beyond the fingertips, by the nib, and again behind the knuckle, and between those it is hidden.
-- So the ground's own mix goes back over the barrel where the index and the thumb's end cover it, and the chalk
-- draws those two again.
GROUNDP = pile{{"lead white", 4}, {"raw umber", 1.5}, {"bone black", 0.55}, {"burnt sienna", 0.15}, name="the ground's own mix"}
local IDX, THB = PJ[6], PJ[7]
cover = mask(function(x, y)
  if x < 380 or y < 640 or x > 760 or y > 1000 then return 0 end
  local v = math.max(part_depth(x, y, IDX), seg_depth(x, y, THB[3], THB[4]), seg_depth(x, y, THB[2], THB[3]))
  return clamp(v + 0.5, 0, 1)
end) * barrel:grow(1.5)
print("covered", cover:area())
local at = {}
for i = 1, #IDX do at[#at + 1] = {IDX[i][1], IDX[i][2]} end
for pass = 1, 2 do
  work(cover, {hand="body", tool={kind="filbert", width=5, lay=2.4}, pile=GROUNDP, coverage=3, clip=true, angle=0.8, fill=true})
  local n = 0; local wet = true
  while wet and n < 300 do wet = false; for _, p in ipairs(at) do if drying(p[1], p[2]) ~= "dry" then wet = true end end; if wet then wait(2 * 24 * 60); n = n + 2 end end
end
local ck = chalk()
local nr = 0
for _, ki in ipairs{6, 7} do
  local pj = PJ[ki]
  local cands = {}
  for i = 1, #pj - 1 do
    local a, b = pj[i], pj[i + 1]
    local L = math.sqrt((b[1] - a[1]) ^ 2 + (b[2] - a[2]) ^ 2) + 1e-9
    local nx, ny = -(b[2] - a[2]) / L, (b[1] - a[1]) / L
    for _, sgn in ipairs{1, -1} do
      local pts = {}
      local t0 = (ki == 7 and i == 1) and 16 or 0
      for t = t0, 40 do local f = t / 40; local r = a[3] + (b[3] - a[3]) * f; pts[#pts + 1] = {a[1] + (b[1] - a[1]) * f + sgn * nx * r, a[2] + (b[2] - a[2]) * f + sgn * ny * r} end
      cands[#cands + 1] = {skip=i, pts=pts}
    end
  end
  for j, c in ipairs(pj) do if not (ki == 7 and j == 1) then
    local pts = {}
    for a = 0, 48 do pts[#pts + 1] = {c[1] + c[3] * math.cos(a / 48 * 2 * math.pi), c[2] + c[3] * math.sin(a / 48 * 2 * math.pi)} end
    cands[#cands + 1] = {pts=pts}
  end end
  for _, cd in ipairs(cands) do
    local run = {}
    local function flush() if #run > 3 then ck:line(run, {pressure=0.9}); nr = nr + 1 end; run = {} end
    for _, p in ipairs(cd.pts) do
      local vis = part_depth(p[1], p[2], pj, cd.skip) < 0.8
      if vis then for kn = ki + 1, #PJ do if part_depth(p[1], p[2], PJ[kn]) > 0 then vis = false; break end end end
      -- only where the new paint is, or close to it: the rest of the drawing is already there
      if vis and cover:grow(14):at(p[1], p[2]) > 0.3 then run[#run + 1] = p else flush() end
    end
    flush()
  end
end
print("chalk runs", nr)
