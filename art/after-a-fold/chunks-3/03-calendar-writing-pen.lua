-- THE CALENDAR, WHAT IS WRITTEN, AND THE PEN. This time the date on the wall is right. On the sheet: the date, a
-- line, and a second line that stops where I stopped. The pen is in my hand, lifted.
palette{scrape={TABLE_F, TABLE_N, TABLE_S, EDGE, SH_TABLE, LEAF_E}}
dry_all({{250, 270}, {PAGE(-0.07, 0.11, STACK_H)[1], PAGE(-0.07, 0.11, STACK_H)[2]}, {PAGE(0, 0, STACK_H)[1], PAGE(0, 0, STACK_H)[2]}})
local CX0, CX1, CZ0, CZ1 = -0.05, 0.17, 1.46, 1.78
function CAL(u, v) return PW(CX0 + u * (CX1 - CX0), WY, CZ0 + v * (CZ1 - CZ0)) end
CALP = pile{{"lead white", 10}, {"raw umber", 0.25}, {"bone black", 0.04}, name="calendar leaf"}
NUMP = pile{{"bone black", 2.5}, {"raw umber", 1}, {"lead white", 0.4}, medium=0.15, name="the 28"}
calm = poly{CAL(0, 0), CAL(1, 0), CAL(1, 1), CAL(0, 1)}
-- its shadow on the wall, down and to the right, away from the window
work(poly{CAL(0.05, -0.05), CAL(1.06, -0.05), CAL(1.06, 0.95), CAL(0.05, 0.95)} - calm, {hand="body", tool="filbert 5", pile=WALL_D, coverage=1.6, clip=true, angle=0, fill=true})
lay(calm, CALP, {w=8, angle=math.pi / 2, at={{CAL(0.5, 0.4)[1], CAL(0.5, 0.4)[2]}}})
lay(poly{CAL(0, 0.8), CAL(1, 0.8), CAL(1, 1), CAL(0, 1)}, BLUE, {w=5, at={{CAL(0.5, 0.9)[1], CAL(0.5, 0.9)[2]}}})
GLY = {
  ["2"] = {{{0.12, 0.74}, {0.3, 0.95}, {0.64, 0.96}, {0.84, 0.76}, {0.78, 0.54}, {0.1, 0.03}}, {{0.1, 0.03}, {0.92, 0.03}}},
  ["8"] = {{{0.5, 0.5}, {0.24, 0.62}, {0.22, 0.82}, {0.5, 0.97}, {0.78, 0.82}, {0.76, 0.62}, {0.5, 0.5}, {0.18, 0.34}, {0.2, 0.14}, {0.5, 0.02}, {0.8, 0.14}, {0.82, 0.34}, {0.5, 0.5}}},
  ["N"] = {{{0.1, 0.02}, {0.1, 0.95}}, {{0.1, 0.95}, {0.85, 0.02}}, {{0.85, 0.02}, {0.85, 0.95}}},
  ["o"] = {{{0.5, 0.6}, {0.2, 0.5}, {0.15, 0.2}, {0.4, 0.02}, {0.7, 0.15}, {0.75, 0.45}, {0.5, 0.6}}},
  ["v"] = {{{0.1, 0.6}, {0.45, 0.02}, {0.8, 0.6}}},
}
function write(at, text, u0, v0, cw, ch, br, p, load, press)
  local i = 0
  for ch1 in text:gmatch(".") do
    for _, st in ipairs(GLY[ch1] or {}) do
      local t = {}; for j, g in ipairs(st) do t[j] = at(u0 + (i + g[1] * 0.78) * cw, v0 + g[2] * ch) end
      br:reload(p, load or 0.5); br:stroke(t, {pressure=press or 0.4})
    end
    i = i + 1
  end
end
local nb = brush{kind="round", width=5, point=0.5, lay=2}
write(function(u, v) return CAL(u, v) end, "28", 0.14, 0.14, 0.37, 0.52, nb, NUMP, 0.8, 0.55)
-- the sheet
INK = pile{{"bone black", 3}, {"Prussian blue", 0.8}, {"lead white", 0.3}, medium=0.2, name="my ink"}
local pen = brush{kind="rigger", width=1.7, point=1}
local seed = 7
local function rnd() seed = (seed * 1103515245 + 12345) % 2147483648; return seed / 2147483648 end
function script(at, u0, u1, v, h, x, br, p, press)
  local u = u0
  while u < u1 - 0.004 do
    local wlen = math.min(0.012 + 0.03 * rnd(), u1 - u)
    local t, k = {}, 0
    for s = 0, wlen, x * 0.5 do
      k = k + 1
      t[#t + 1] = at(u + s, v + x * (0.5 + 0.5 * math.sin(k * 2.1 + rnd() * 0.8)) + ((rnd() < 0.12) and x * 0.9 or 0), h)
    end
    if #t > 1 then br:reload(p, 0.5); br:stroke(t, {pressure=press or 0.38, clip=NH}) end
    u = u + wlen + 0.006 + 0.004 * rnd()
  end
end
local dpen = brush{kind="round", width=2.6, point=0.6, lay=2}
write(function(u, v) return PAGE(u, v, STACK_H) end, "28", -0.086, 0.112, 0.012, 0.017, dpen, INK, 0.6, 0.42)
write(function(u, v) return PAGE(u, v, STACK_H) end, "Nov", -0.054, 0.112, 0.011, 0.015, dpen, INK, 0.6, 0.4)
local c, s = math.cos(math.rad(-5)), math.sin(math.rad(-5))
local dm, dd = NIB[1] + 0.045, NIB[2] - 0.325
local nu, nv = dm * c + dd * s, -dm * s + dd * c
print(string.format("nib over the sheet at u %.3f, v %.3f", nu, nv))
script(PAGE, -0.086, 0.088, nv + 0.022, STACK_H, 0.0034, pen, INK)
script(PAGE, -0.086, nu - 0.006, nv, STACK_H, 0.0034, pen, INK)
-- THE PEN: its shadow on the sheet, off to the left because it is in the air; then the barrel, then the nib
local shb = brush{kind="round", width=3, point=0.5, lay=2}
local sp = {}
for i = 0, 5 do local t = i * 0.008; local h = NIB[3] + t * PEN_U[3]
  sp[#sp + 1] = P3(NIB[1] + t * PEN_U[1] - 0.45 * (h - STACK_H), NIB[2] + t * PEN_U[2] - 1.0 * (h - STACK_H), STACK_H) end
shb:reload(SH_PAPER, 0.8); shb:stroke(sp, {pressure={0.3, 0.5}, clip=NH * sheetm})
PENP = pile{{"bone black", 3}, {"raw umber", 1}, name="the pen"}
PEN_L2 = pile{{"lead white", 3}, {"bone black", 1}, {"cobalt blue", 0.15}, name="light along the pen"}
STEEL = pile{{"lead white", 2.5}, {"bone black", 1.2}, {"raw umber", 0.3}, name="nib"}
local T0, T1 = 0.03, PEN_L
local bp, bw = {}, {}
for i = 0, 6 do local t = T0 + (T1 - T0) * i / 6; bp[#bp + 1] = pen_at(t); bw[#bw + 1] = pen_w(t) * (i == 0 and 0.7 or 1) end
barrel = ribbon(bp, bw)
work(barrel, {hand="body", tool={kind="filbert", width=6, lay=2.4}, pile=PENP, coverage=3, clip=true, angle=math.atan(bp[7][2] - bp[1][2], bp[7][1] - bp[1][1]), fill=true})
local nibb = brush{kind="round", width=3.2, point=0.9, lay=2.2}
nibb:reload(STEEL, 0.9); nibb:stroke({pen_at(0.031), pen_at(0.015), pen_at(0.0)}, {pressure={0.7, 0.45, 0.12}})
dry_all({{bp[4][1], bp[4][2]}})
local gl = brush{kind="round", width=2.2, point=0.6, lay=2.5}
local ang = math.atan(bp[7][2] - bp[1][2], bp[7][1] - bp[1][1])
local ox, oy = math.sin(ang) * 0.28, -math.cos(ang) * 0.28
gl:reload(PEN_L2, 0.8); gl:stroke({{bp[2][1] + ox * bw[2], bp[2][2] + oy * bw[2]}, {bp[4][1] + ox * bw[4], bp[4][2] + oy * bw[4]}, {bp[6][1] + ox * bw[6], bp[6][2] + oy * bw[6]}}, {pressure=0.3})
dry_all({{bp[4][1], bp[4][2]}, {bp[2][1], bp[2][2]}})
-- the pen is held UNDER the forefinger and the end of the thumb: the ground's own mix goes back over the barrel
-- there, and the chalk draws those two again
GROUNDP = pile{{"lead white", 10}, {"raw umber", 0.6}, {"yellow ochre", 0.2}, name="the ground's own mix"}
local IDX, THB = PJ[6], PJ[7]
cover = mask(function(x, y)
  if x < 120 or y < 820 or x > 620 or y > 1150 then return 0 end
  local v = math.max(part_depth(x, y, IDX), seg_depth(x, y, THB[3], THB[4]), seg_depth(x, y, THB[2], THB[3]))
  return clamp(v + 0.5, 0, 1)
end) * barrel:grow(1.5)
print("covered", cover:area())
local at = {}
for i = 1, #IDX do at[#at + 1] = {IDX[i][1], IDX[i][2]} end
for pass = 1, 2 do
  work(cover, {hand="body", tool={kind="filbert", width=5, lay=2.4}, pile=GROUNDP, coverage=3, clip=true, angle=0.8, fill=true})
  dry_all(at)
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
  for j, c2 in ipairs(pj) do if not (ki == 7 and j == 1) then
    local pts = {}
    for a = 0, 48 do pts[#pts + 1] = {c2[1] + c2[3] * math.cos(a / 48 * 2 * math.pi), c2[2] + c2[3] * math.sin(a / 48 * 2 * math.pi)} end
    cands[#cands + 1] = {pts=pts}
  end end
  for _, cd in ipairs(cands) do
    local run = {}
    local function flush() if #run > 3 then ck:line(run, {pressure=0.9}); nr = nr + 1 end; run = {} end
    for _, p in ipairs(cd.pts) do
      local vis = part_depth(p[1], p[2], pj, cd.skip) < 0.8
      if vis then for kn = ki + 1, #PJ do if part_depth(p[1], p[2], PJ[kn]) > 0 then vis = false; break end end end
      if vis and cover:grow(14):at(p[1], p[2]) > 0.3 then run[#run + 1] = p else flush() end
    end
    flush()
  end
end
print("chalk runs", nr)
