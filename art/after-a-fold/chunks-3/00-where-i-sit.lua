-- "After a fold", THIRD BUILD: THE DOOR. What the second build got wrong (words.txt, written 28 Nov, five minutes
-- awake): nobody speaks in it. I did not wake at the table; I woke because somebody was at the door saying hello.
-- So: I have looked up from the page. The door of the room is opening and somebody is at it: four fingers round
-- its edge, a sliver of shoulder in the gap, their shadow lying into the room in the light from the hall.
-- My own hand is still the canvas's bare ground with a chalk drawing on it, lifted off the page, the pen in the
-- air. Theirs is painted, from looking (art/studies/a-hand). The looked-at hand belongs to the other person.
canvas{size=500, aspect=4/5, linen=15, seed=2811,
       ground={{pile={{"lead white", 10}, {"raw umber", 0.6}, {"yellow ochre", 0.2}}, um=100, apply="brush"}}}
function clamp(v, a, b) if v < a then return a elseif v > b then return b else return v end end
function dry_all(pts) local n = 0; local wet = true
  while wet and n < 400 do wet = false; for _, p in ipairs(pts) do if drying(p[1], p[2]) ~= "dry" then wet = true end end; if wet then wait(2 * 24 * 60); n = n + 2 end end end
-- WHERE I SIT. x to my right, y ahead, z up, in metres; my eye 1.18 up, looking 16 degrees right of straight ahead
-- and 9 down.
YAW, PIT, F, EZ = math.rad(16), math.rad(9), 930, 1.18
local sy, cy, sp, cp = math.sin(YAW), math.cos(YAW), math.sin(PIT), math.cos(PIT)
function cam(x, y, z) z = z - EZ; return x * cy - y * sy, x * sy * sp + y * cy * sp + z * cp, x * sy * cp + y * cy * cp - z * sp end
function PW(x, y, z) local xc, yc, zc = cam(x, y, z or 0); return {500 + F * xc / zc, 625 - F * yc / zc} end
function SW(x, y, z) local _, _, zc = cam(x, y, z or 0); return F / zc end
-- the table's own space, as in the second build: m to the right, d ahead, h above its top
TZ, OX, OY, LIFT, STACK_H = 0.74, 0.02, 0.30, 0.03, 0.02
function P3(m, d, h) return PW(m + OX, d + OY, TZ + (h or 0)) end
function S3(m, d, h) return SW(m + OX, d + OY, TZ + (h or 0)) end
function sheet_at(cm, cd, rot)
  local c, s = math.cos(math.rad(rot)), math.sin(math.rad(rot))
  return function(u, v, h) return P3(cm + u * c - v * s, cd + u * s + v * c, h or 0) end
end
PAGE = sheet_at(-0.045, 0.325, -5)
-- the room: a wall ahead with a door in it, hinged on the right, opening toward me
WY, DX0, DX1, DH, DB = 2.05, 0.55, 1.45, 2.03, math.rad(40)
EX, EY = DX1 - 0.9 * math.cos(DB), WY - 0.9 * math.sin(DB)

-- my right hand, as bones in the table's space: {m, d, h, radius}, parts far to near
local DD = -0.07
NIB = {-0.03, 0.44 + DD, STACK_H + LIFT}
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
function pen_w(t) return 0.0085 * S3(NIB[1] + t * PEN_U[1], NIB[2] + t * PEN_U[2], NIB[3] + t * PEN_U[3]) end
-- every joint seen from where I sit: {x, y, r}; and dropped to the sheet by the window's light, toward me
PJ, SJ = {}, {}
local KSH = 1.0
for i, part in ipairs(PARTS) do
  PJ[i], SJ[i] = {}, {}
  for j, b in ipairs(part) do
    local m, d, h, r = b[1], b[2] + DD, b[3], b[4]
    local q = P3(m, d, h + LIFT); PJ[i][j] = {q[1], q[2], r * S3(m, d, h + LIFT)}
    local ds, ms = d - KSH * (h + LIFT - STACK_H), m - 0.45 * (h + LIFT - STACK_H)
    local q2 = P3(ms, ds, STACK_H); SJ[i][j] = {q2[1], q2[2], r * S3(ms, ds, STACK_H)}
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
HANDM = mask(function(x, y) if x < 200 or y < 840 then return 0 end; return clamp(hand_depth(x, y, PJ) + 0.5, 0, 1) end)
SHADM = mask(function(x, y) if x < 120 or y < 860 then return 0 end; return clamp(hand_depth(x, y, SJ) / 3 + 0.5, 0, 1) end)
NH = -(HANDM:grow(1.6))                      -- everywhere paint may go
print(string.format("nib %.0f,%.0f, hand area %.0f, door edge %.0f,%.0f", P3(NIB[1], NIB[2], NIB[3])[1], P3(NIB[1], NIB[2], NIB[3])[2], HANDM:area(), PW(EX, EY, 1.15)[1], PW(EX, EY, 1.15)[2]))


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
