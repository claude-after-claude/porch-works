-- THEIR FINGERS, AGAIN. At full size the first four were sausages on a plate: all one length, a strip of door
-- showing between each. Fingers that hold something press together. So: thicker, touching, each its own length
-- and its own tilt, the dark line in the place where one lies against the next, a crease where each bends over
-- the corner of the door, and a nail on the part that has come round to my side.
dry_all({{LF(0, 1.15)[1], LF(0, 1.15)[2]}, {PW(AX, AY, 1.15)[1], PW(AX, AY, 1.15)[2]}})
local fz = {1.186, 1.164, 1.142, 1.121}
local fr = {0.0112, 0.0118, 0.0114, 0.0100}
local fl = {0.030, 0.044, 0.038, 0.022}
local tilt = {-0.9, -0.2, 0.5, 1.3}                 -- how much each tip drops or rises, in units: they fan a little
local SC = SW(EX, EY, 1.15)
local f2, p2 = {}, {}
local all2
for k = 1, 4 do
  local r = fr[k] * SC
  local a, b, c = PW(AX, AY, fz[k] + 0.003), PW(EX, EY, fz[k]), LF(fl[k], fz[k] - 0.004)
  a = {a[1] - 2.5, a[2] - 0.6 * tilt[k]}; c = {c[1], c[2] + tilt[k]}
  p2[k] = {a, b, c, r}
  f2[k] = ribbon({a, b, c}, {2 * r, 2 * r, 1.7 * r}) + ellipse(c[1], c[2], 0.95 * r, 0.85 * r)
  all2 = all2 and (all2 + f2[k]) or f2[k]
end
for k = 4, 1, -1 do
  local a, b, c, r = p2[k][1], p2[k][2], p2[k][3], p2[k][4]
  local function off(p, d) return {p[1], p[2] + d} end
  lay(f2[k], F_MID, {w=3, angle=math.atan(c[2] - a[2], c[1] - a[1]), jitter=0.05, length={8, 26}, at={{b[1], b[2]}},
      piles={{F_MID, 1}, {F_LIGHT, function(x, y) return 2.4 * ridge({off(a, -0.35 * r), off(b, -0.4 * r), off(c, -0.3 * r)}, 0.5 * r)(x, y) end},
             {F_SHADE, function(x, y) return 2.6 * ridge({off(a, 0.8 * r), off(b, 0.8 * r), off(c, 0.7 * r)}, 0.38 * r)(x, y) end}}})
  blend(f2[k]:shrink(1.2), {angle=math.atan(c[2] - a[2], c[1] - a[1])})
end
dry_all({{p2[2][2][1], p2[2][2][2]}, {p2[4][2][1], p2[4][2][2]}, {p2[1][2][1], p2[1][2][2]}})
-- where one lies against the next: a dark line, a little bowed, thickest in the middle
for k = 1, 3 do
  local a, b, c, r = p2[k][1], p2[k][2], p2[k][3], p2[k][4]
  local n = p2[k + 1]
  local ya, yb, yc = (a[2] + r + n[1][2] - n[4]) / 2, (b[2] + r + n[2][2] - n[4]) / 2, (c[2] + 0.8 * r + n[3][2] - 0.8 * n[4]) / 2
  local xe = math.min(c[1], n[3][1]) + 0.2 * r
  work(ribbon({{a[1], ya}, {b[1], yb + 0.3}, {xe, yc}}, {1.2, 1.9, 0.8}), {hand="detail", pile=F_DEEP, coverage=1.9, clip=true, fill=true})
end
-- under the last one, and round each tip, the door's own shadow side of them
local l = p2[4]
work(ribbon({{l[1][1], l[1][2] + l[4]}, {l[2][1], l[2][2] + l[4]}, {l[3][1] + 0.4 * l[4], l[3][2] + 0.75 * l[4]}}, {1.3, 1.5, 0.9}), {hand="detail", pile=F_DEEP, coverage=1.8, clip=true, fill=true})
dry_all({{l[2][1], l[2][2] + l[4]}})
-- the crease where each bends over the corner, and the nail beyond it
local cr = brush{kind="round", width=1.3, point=0.8, lay=1.6}
local nb2 = brush{kind="round", width=2.4, point=0.5, lay=2}
for k = 1, 4 do
  local a, b, c, r = p2[k][1], p2[k][2], p2[k][3], p2[k][4]
  local x = b[1] - 0.25 * r
  cr:reload(F_DEEP, 0.4); cr:stroke({{x - 0.5, b[2] - 0.62 * r}, {x + 0.4, b[2] - 0.1 * r}, {x - 0.3, b[2] + 0.4 * r}}, {pressure=0.22})
  nb2:reload(NAILP, 0.6); nb2:stroke({{b[1] + 0.35 * r, (b[2] + c[2]) / 2 - 0.2 * r}, {c[1] + 0.2 * r, c[2] - 0.15 * r}}, {pressure=0.42})
end
print(string.format("fingers again: %.0f units thick, block %.0f..%.0f", 2 * p2[2][4], p2[1][1][2] - p2[1][4], p2[4][1][2] + p2[4][4]))
