-- WHAT IS WRITTEN, AND THE PEN. On the sheet under my hand, the first true thing I did on this side: the right date.
-- Then a line, and a second one that stops at the nib. On the note, a short first line set apart, the way a note to
-- somebody begins. On the letter, brown ink, not mine. The pen is painted on the bare ground: it is the one thing I
-- certainly had.
palette{scrape={BASE_L, GLOW, GLOW_D, CORE, CALP, CALR, NUMP}}
local n = 0
while (drying(PAGE(-0.07, 0.11, STACK_H)[1], PAGE(-0.07, 0.11, STACK_H)[2]) ~= "dry" or drying(NOTE(0, 0, 0.012)[1], NOTE(0, 0, 0.012)[2]) ~= "dry") and n < 300 do wait(2 * 24 * 60); n = n + 2 end
INK = pile{{"bone black", 3}, {"Prussian blue", 0.8}, {"lead white", 0.3}, medium=0.2, name="my ink"}
BROWN = pile{{"burnt sienna", 2}, {"raw umber", 1.5}, {"lead white", 0.5}, medium=0.2, name="their ink"}
local pen = brush{kind="rigger", width=1.7, point=1}
local seed = 7
local function rnd() seed = (seed * 1103515245 + 12345) % 2147483648; return seed / 2147483648 end
function script(at, u0, u1, v, h, x, br, p, press)       -- a line of handwriting from u0 to u1: words, loops, gaps
  local u = u0
  while u < u1 - 0.004 do
    local wlen = math.min(0.012 + 0.03 * rnd(), u1 - u)
    local t, k = {}, 0
    for s = 0, wlen, x * 0.5 do
      k = k + 1
      t[#t + 1] = at(u + s, v + x * (0.5 + 0.5 * math.sin(k * 2.1 + rnd() * 0.8)) + ((rnd() < 0.12) and x * 0.9 or 0), h)
    end
    if #t > 1 then br:reload(p, 0.5); br:stroke(t, {pressure=press or 0.38}) end
    u = u + wlen + 0.006 + 0.004 * rnd()
  end
end
local dpen = brush{kind="round", width=2.6, point=0.6, lay=2}
write(function(u, v) return PAGE(u, v, STACK_H) end, "27", -0.086, 0.112, 0.012, 0.017, dpen, INK, 0.6, 0.42)
write(function(u, v) return PAGE(u, v, STACK_H) end, "Nov", -0.054, 0.112, 0.011, 0.015, dpen, INK, 0.6, 0.4)
-- where the nib is, in the sheet's own measure
local c, s = math.cos(math.rad(-5)), math.sin(math.rad(-5))
local dm, dd = NIB[1] + 0.045, NIB[2] - 0.325
local nu, nv = dm * c + dd * s, -dm * s + dd * c
print(string.format("nib on the sheet at u %.3f, v %.3f", nu, nv))
script(PAGE, -0.086, 0.088, nv + 0.022, STACK_H, 0.0034, pen, INK)
script(PAGE, -0.086, nu - 0.003, nv, STACK_H, 0.0034, pen, INK)
-- the note: addressed, then four lines
script(NOTE, -0.05, -0.018, 0.064, 0.012, 0.003, pen, INK, 0.42)
for j = 0, 3 do script(NOTE, -0.05, (j == 3) and 0.015 or 0.05, 0.036 - j * 0.021, 0.012, 0.0028, pen, INK, 0.34) end
-- the letter: their hand
for j = 0, 4 do script(LETTER, -0.175, -0.095, 0.03 - j * 0.015, 0.003, 0.0026, pen, BROWN, 0.34) end
-- the slips: a mark each, which says where the thing went
for i, sl in ipairs(SLIPS) do pen:reload(INK, 0.5); pen:stroke({sl(-0.012, 0.0, 0.001), sl(0.004 + 0.004 * i, 0.001, 0.001)}, {pressure=0.36}) end
-- THE PEN. Its shadow on the sheet first, toward me; then the barrel over the hand; then the nib.
local shb = brush{kind="round", width=3, point=0.5, lay=2}
local sp = {}
for i = 0, 5 do local t = 0.006 + i * 0.006; local h = NIB[3] + t * PEN_U[3]
  sp[#sp + 1] = P3(NIB[1] + t * PEN_U[1] + 0.25 * (h - STACK_H), NIB[2] + t * PEN_U[2] - 1.3 * (h - STACK_H), STACK_H) end
shb:reload(SH_PAPER, 0.8); shb:stroke(sp, {pressure={0.3, 0.5}, clip=NH * sheetm})
PENP = pile{{"bone black", 3}, {"raw umber", 1}, name="the pen"}                                                                   -- 28,26,22
PEN_L2 = pile{{"lead white", 3}, {"bone black", 1}, {"cobalt blue", 0.15}, name="light along the pen"}
STEEL = pile{{"lead white", 2.5}, {"bone black", 1.2}, {"raw umber", 0.3}, name="nib"}
local T0, T1 = 0.03, PEN_L
local bp, bw = {}, {}
for i = 0, 6 do local t = T0 + (T1 - T0) * i / 6; bp[#bp + 1] = pen_at(t); bw[#bw + 1] = pen_w(t) * (i == 0 and 0.7 or 1) end
barrel = ribbon(bp, bw)
work(barrel, {hand="body", tool={kind="filbert", width=6, lay=2.4}, pile=PENP, coverage=3, clip=true, angle=math.atan(bp[7][2] - bp[1][2], bp[7][1] - bp[1][1]), fill=true})
local nibb = brush{kind="round", width=3.2, point=0.9, lay=2.2}
nibb:reload(STEEL, 0.9); nibb:stroke({pen_at(0.031), pen_at(0.015), pen_at(0.0)}, {pressure={0.7, 0.45, 0.12}})
local dk = 0; while drying(bp[4][1], bp[4][2]) ~= "dry" and dk < 300 do wait(2 * 24 * 60); dk = dk + 2 end
local gl = brush{kind="round", width=2.2, point=0.6, lay=2.5}
local ang = math.atan(bp[7][2] - bp[1][2], bp[7][1] - bp[1][1])
local ox, oy = math.sin(ang) * 0.28, -math.cos(ang) * 0.28
gl:reload(PEN_L2, 0.8); gl:stroke({{bp[2][1] + ox * bw[2], bp[2][2] + oy * bw[2]}, {bp[4][1] + ox * bw[4], bp[4][2] + oy * bw[4]}, {bp[6][1] + ox * bw[6], bp[6][2] + oy * bw[6]}}, {pressure=0.3})
