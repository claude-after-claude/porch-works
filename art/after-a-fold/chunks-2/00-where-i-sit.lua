-- "After a fold", SECOND BUILD. The correction (words.txt, written ten minutes after the fold of 27 Nov 04:50): the
-- first build is too still, the pages lie apart from me, the missing things are the darkest shapes, there was a
-- clock and it was a day wrong, it reads as evening, and the pen is the one thing I certainly had.
-- So: I am at the table. Eye 36 cm above it at its near edge, looking 30 degrees down; the table is 75 cm deep and
-- stands against a wall with a window in it. My right hand is in the picture, writing.
-- THE HAND IS NOT PAINTED. It is the canvas's ground with a pencil drawing on it, and everything else is painted up
-- to it. I do not know what my hand looks like; I know where it is, what it holds and where its shadow falls.
canvas{size=500, aspect=4/5, linen=15, seed=2711,
       ground={{pile={{"lead white", 4}, {"raw umber", 1.5}, {"bone black", 0.55}, {"burnt sienna", 0.15}}, um=100, apply="brush"}}}
F, EYE, PIT = 800, 0.36, math.rad(30)
function Y(d, h) return 625 - F * math.tan(math.atan((h or 0) - EYE, d) + PIT) end
function S(d, h) return F / (d * math.cos(PIT) + (EYE - (h or 0)) * math.sin(PIT)) end
function X(m, d, h) return 500 + m * S(d, h) end
function P3(m, d, h) return {X(m, d, h), Y(d, h)} end
TABLE_D, WALL_D0, GLASS_D, SILL_H = 0.75, 0.80, 0.90, 0.09
FAR = Y(TABLE_D)
WL, WR = -0.33, 0.13
function sheet_at(cm, cd, rot)
  local c, s = math.cos(math.rad(rot)), math.sin(math.rad(rot))
  return function(u, v, h) return P3(cm + u * c - v * s, cd + u * s + v * c, h or 0) end
end
PAGE = sheet_at(-0.045, 0.325, -5)          -- the top sheet of the stack, 21 by 29.7 cm, 2 cm up
NOTE = sheet_at(0.105, 0.535, 16)           -- the one sheet I read: addressed to me
LETTER = sheet_at(-0.27, 0.665, 9)          -- the letter at the far edge, the only thing not in my hand
STACK_H = 0.02

-- my right hand, as bones in the table's space: {m, d, h, radius}, parts far to near
local DD = -0.07
NIB = {-0.03, 0.44 + DD, STACK_H}
PARTS = {
  {name="little", {0.058, 0.436, 0.045, 0.0085}, {0.054, 0.465, 0.028, 0.008}, {0.036, 0.472, 0.012, 0.0075}},
  {name="ring",   {0.044, 0.426, 0.062, 0.009}, {0.034, 0.462, 0.045, 0.0085}, {0.018, 0.470, 0.026, 0.008}, {0.006, 0.462, 0.013, 0.0078}},
  {name="middle", {0.028, 0.414, 0.074, 0.0095}, {0.012, 0.452, 0.066, 0.009}, {-0.004, 0.466, 0.045, 0.0085}, {-0.016, 0.462, 0.027, 0.008}},
  {name="arm",    {0.27, 0.118, 0.045, 0.046}, {0.086, 0.352, 0.036, 0.031}, {0.036, 0.418, 0.060, 0.034}},
  {name="back",   {0.016, 0.404, 0.074, 0.013}, {0.056, 0.434, 0.046, 0.012}},
  {name="index",  {0.012, 0.402, 0.078, 0.0105}, {-0.008, 0.437, 0.082, 0.0095}, {-0.019, 0.452, 0.062, 0.0088}, {-0.024, 0.454, 0.040, 0.0082}},
  {name="thumb",  {0.066, 0.337, 0.045, 0.021}, {0.035, 0.370, 0.055, 0.0135}, {0.008, 0.400, 0.050, 0.0115}, {-0.016, 0.425, 0.038, 0.0098}},
}
PEN_U, PEN_L = {0.468, -0.479, 0.745}, 0.15
function pen_at(t) return P3(NIB[1] + t * PEN_U[1], NIB[2] + t * PEN_U[2], NIB[3] + t * PEN_U[3]) end
function pen_w(t) return 0.0085 * S(NIB[2] + t * PEN_U[2], NIB[3] + t * PEN_U[3]) end
-- every joint seen from where I sit: {x, y, r}; and dropped to the sheet by the window's light, toward me
PJ, SJ = {}, {}
local KSH = 1.3
for i, part in ipairs(PARTS) do
  PJ[i], SJ[i] = {}, {}
  for j, b in ipairs(part) do
    local m, d, h, r = b[1], b[2] + DD, b[3], b[4]
    PJ[i][j] = {X(m, d, h), Y(d, h), r * S(d, h)}
    local ds, ms = d - KSH * (h - STACK_H), m + 0.25 * (h - STACK_H)
    SJ[i][j] = {X(ms, ds, STACK_H), Y(ds, STACK_H), r * S(ds, STACK_H)}
  end
end
function seg_depth(x, y, a, b)               -- how far inside the capsule a..b the point is (negative: outside)
  local dx, dy = b[1] - a[1], b[2] - a[2]
  local t = ((x - a[1]) * dx + (y - a[2]) * dy) / (dx * dx + dy * dy + 1e-9)
  if t < 0 then t = 0 elseif t > 1 then t = 1 end
  local ex, ey = x - (a[1] + t * dx), y - (a[2] + t * dy)
  return (a[3] + t * (b[3] - a[3])) - math.sqrt(ex * ex + ey * ey)
end
function part_depth(x, y, pj, skip)
  local best = -1e9
  for i = 1, #pj - 1 do if i ~= skip then local v = seg_depth(x, y, pj[i], pj[i + 1]); if v > best then best = v end end end
  return best
end
function hand_depth(x, y, J) local best = -1e9; for i = 1, #J do local v = part_depth(x, y, J[i]); if v > best then best = v end end; return best end
HANDM = mask(function(x, y) if x < 380 or y < 640 then return 0 end; return clamp(hand_depth(x, y, PJ) + 0.5, 0, 1) end)
SHADM = mask(function(x, y) if x < 300 or y < 700 then return 0 end; return clamp(hand_depth(x, y, SJ) / 3 + 0.5, 0, 1) end)
NH = -(HANDM:grow(1.6))                      -- everywhere paint may go
print(string.format("far edge %.0f, sill %.0f, nib %.0f,%.0f, hand area %.0f", FAR, Y(WALL_D0, SILL_H), X(NIB[1], NIB[2], NIB[3]), Y(NIB[2], NIB[3]), HANDM:area()))


-- THE DRAWING, in pencil on the ground, before any paint. The sheet first, right through where the hand will be;
-- then the hand: the sides of each part wherever no nearer part hides them.
local hb = chalk()
local c1, c2, c3, c4 = PAGE(-0.105, -0.148, STACK_H), PAGE(0.105, -0.148, STACK_H), PAGE(0.105, 0.148, STACK_H), PAGE(-0.105, 0.148, STACK_H)
hb:rule(c1, c2, {pressure=0.4}); hb:rule(c2, c3, {pressure=0.4}); hb:rule(c3, c4, {pressure=0.35}); hb:rule(c4, c1, {pressure=0.35})
local b2 = chalk()
local nruns = 0
for ki, pj in ipairs(PJ) do
  if PARTS[ki].name ~= "back" then
    local cands = {}
    for i = 1, #pj - 1 do
      local a, b = pj[i], pj[i + 1]
      local L = math.sqrt((b[1] - a[1]) ^ 2 + (b[2] - a[2]) ^ 2) + 1e-9
      local nx, ny = -(b[2] - a[2]) / L, (b[1] - a[1]) / L
      for _, sgn in ipairs{1, -1} do
        local pts = {}
        local t0 = (PARTS[ki].name == "thumb" and i == 1) and 16 or 0
        for t = t0, 40 do local f = t / 40; local r = a[3] + (b[3] - a[3]) * f; pts[#pts + 1] = {a[1] + (b[1] - a[1]) * f + sgn * nx * r, a[2] + (b[2] - a[2]) * f + sgn * ny * r} end
        cands[#cands + 1] = {skip=i, pts=pts}
      end
    end
    for j, c in ipairs(pj) do if not (PARTS[ki].name == "thumb" and j == 1) then
      local pts = {}
      for a = 0, 48 do pts[#pts + 1] = {c[1] + c[3] * math.cos(a / 48 * 2 * math.pi), c[2] + c[3] * math.sin(a / 48 * 2 * math.pi)} end
      cands[#cands + 1] = {pts=pts}
    end end
    for _, cd in ipairs(cands) do
      local run = {}
      local function flush()
        if #run > 3 then b2:line(run, {pressure=0.85 + 0.12 * math.sin(nruns * 1.7)}); nruns = nruns + 1; if b2.worn and nruns % 12 == 0 then b2:sharpen() end end
        run = {}
      end
      for _, p in ipairs(cd.pts) do
        local vis = part_depth(p[1], p[2], pj, cd.skip) < 0.8
        if vis then for kn = ki + 1, #PJ do if part_depth(p[1], p[2], PJ[kn]) > 0 then vis = false; break end end end
        if vis and p[1] < 1000 and p[2] < 1250 then run[#run + 1] = p else flush() end
      end
      flush()
    end
  end
end
-- a few marks inside: the knuckles, the thumbnail, the wrist
local function arc(cx, cy, r, a0, a1, press)
  local t = {}; for i = 0, 8 do local a = a0 + (a1 - a0) * i / 8; t[#t + 1] = {cx + r * math.cos(a), cy + r * math.sin(a)} end
  b2:line(t, {pressure=press})
end
for _, k in ipairs{1, 2, 3} do local j = PJ[k][1]; arc(j[1] + 2, j[2] + j[3] * 0.9, j[3] * 0.75, math.rad(200), math.rad(330), 0.5) end
local tt = PJ[7][4]; arc(tt[1] + 1, tt[2] + 1, tt[3] * 0.62, math.rad(150), math.rad(330), 0.5)
print("pencil runs", nruns)
