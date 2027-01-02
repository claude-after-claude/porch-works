-- KIT'S INK, where the two slate bands arrive and for a hand below: the black outline on both sides, the lines that
-- sag across the one and run down the other, small cream flecks. All of it gives out as the print becomes paint.
clear(); dry_all(FALL_AT); dry_all(STRAW_AT)
local bk, isl, pa = mix("black"), mix("inkslate"), mix("paper")
local S = F.straw
local function down(x, y0, y1, w0, w1, p)        -- a line straight down, in pieces, thinning
  local n = math.max(1, math.ceil((y1 - y0) / 30))
  for k = 1, n do
    local a, b = y0 + (y1 - y0) * (k - 1) / n, y0 + (y1 - y0) * k / n
    stroke({x, a}, {x, b + 0.6}, p, w0 + (w1 - w0) * (k - 0.5) / n, {kind="round", piece=30, wobble=0.05})
  end
end
for _, x in ipairs({S.l, S.r}) do down(x, 0, 150, 3.3, 1.8, bk); down(x, 150, S.y - 3, 1.7, 1.2, isl) end
local sx0, sx1 = S.l + 1, S.r - 1
for _, ry in ipairs(F.ring_ys) do
  local sag = S.sag + 3.5 * clamp(1 - ry / 110, 0, 1)
  local pts = {}
  for k = 0, 8 do local u = k / 8; pts[#pts + 1] = {sx0 + (sx1 - sx0) * u, ry + sag * (1 - (2 * u - 1) ^ 2)} end
  line(pts, bk, 2.4 - 1.3 * clamp(ry / 100, 0, 1), {load=0.8, ends=0.7, wobble=0.04})
end
-- the wide band: its two sides, then Kit's own lines where Kit left them
local Fl = F.fall
local function edge(l0, l1, y, ph) return l0 + (l1 - l0) * (y / Fl.y) ^ 1.3 + 1.6 * math.sin(y / ph[1] + ph[2]) end
for _, e in ipairs({{Fl.l0, Fl.l1, {31.0, 0.0}}, {Fl.r0, Fl.r1, {27.0, 2.0}}}) do
  local prev = {edge(e[1], e[2], 0, e[3]), 0}
  for y = 15, 150, 15 do
    local cur = {edge(e[1], e[2], y, e[3]), y}
    stroke(prev, cur, bk, 2.7 - 1.5 * y / 150, {kind="round", piece=30, wobble=0.05}); prev = cur
  end
  for y = 165, 240, 15 do                              -- and on, in the water's own dark, thinning out
    local cur = {edge(e[1], e[2], y, e[3]), y}
    stroke(prev, cur, isl, 1.3 - 0.6 * (y - 150) / 90, {kind="round", piece=30, wobble=0.05}); prev = cur
  end
end
for _, ln in ipairs(F.fall_lines) do                 -- each gives out at its own length: black, then the water's own dark, thinning
  local n = #ln - 1
  for k = 1, n do
    local f = (k - 0.5) / n
    stroke({ln[k][1], ln[k][2]}, {ln[k + 1][1], ln[k + 1][2] + 0.5}, (f < 0.55) and bk or isl, 2.0 - 1.2 * f, {kind="round", piece=30, wobble=0.05, e1=(k == n) and 0.3 or 0.8})
  end
end
-- the waste pipe: outlined and ringed like the band it answers
local Pp = F.pipe
down(Pp.l, F.pipe_top + 3, 700, 1.8, 1.8, bk); down(Pp.r, F.pipe_top + 3, 700, 1.8, 1.8, bk)
for _, ry in ipairs(F.pipe_rings) do
  if ry < 698 then
    local pts = {}
    for k = 0, 6 do local u = k / 6; pts[#pts + 1] = {Pp.l + 1 + (Pp.r - Pp.l - 2) * u, ry + 3.0 * (1 - (2 * u - 1) ^ 2)} end
    line(pts, bk, 1.5, {load=0.8, ends=0.7, wobble=0.04})
  end
end
dry_all({{S.l, 60}, {Fl.l0 + 4, 60}, {680, 60}})
for _, g in ipairs(F.cream) do line({{g[1], g[2]}, {(g[1] + g[3]) / 2, (g[2] + g[4]) / 2}, {g[3], g[4]}}, pa, 1.6, {load=0.7, ends=0.55, wobble=0.05}) end
for _, f in ipairs(F.flecks) do dab(f[1], f[2], pa, 1.2, {load=0.7}) end
