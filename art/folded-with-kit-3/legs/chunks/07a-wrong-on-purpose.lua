-- WRONG ON PURPOSE: its laces are tied to each other. One red lace leaves the rear boot's top eyelets, sags to a bow
-- in the gap between the two skates, and goes on across the front boot's ankle to that boot's own top eyelets.
-- (The helmet in the head has a chin strap. It turns out to be needed.)
clear(); dry_all({{281, 489}, {450, 503}, {498, 500}})
local ld, lm, ll = mix("laced"), mix("lace"), mix("lacel")
local K1, K2, B = {281, 489}, {498, 500}, {357, 514}
local function sag(a, b, drop, n)
  local pts = {}
  for i = 0, n do local t = i / n; pts[#pts + 1] = {a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t + drop * 4 * t * (1 - t)} end
  return pts
end
local function shift(pts, dy) local t = {}; for i, q in ipairs(pts) do t[i] = {q[1], q[2] + dy} end; return t end
local S1, S2 = sag(K1, B, 6, 9), sag(B, K2, 6, 15)
local L1 = {B, {349, 507}, {340, 502}, {334, 505}, {337, 511}, {347, 514}, B}          -- the bow's two loops
local L2 = {B, {365, 507}, {374, 503}, {380, 507}, {376, 513}, {366, 515}, B}
local E1 = {B, {354, 521}, {351, 528}, {352, 535}}                                      -- and its two ends
local E2 = {B, {361, 522}, {365, 529}, {363, 536}}
local ALL = {S1, S2, L1, L2, E1, E2}
local AT = {{320, 505}, {420, 512}, {470, 505}, {357, 514}}
-- A lace is a flat woven band, not a line: its shaded underside first, then the lace, then the light along its top,
-- and the bow's loops are darker inside than out. (Third canvas: "flat and hastily drawn compared to the shaded boots".)
for _, s in ipairs(ALL) do cord(shift(s, 1.0), ld, 4.0) end
dry_all(AT)
for pass = 1, 2 do
  for _, s in ipairs(ALL) do cord(s, lm, 3.0) end
  dab(B[1], B[2], lm, 5.0)
  dry_all(AT)
end
for _, s in ipairs({S1, S2}) do cord(shift(s, -0.8), ll, 1.2, {load=0.6, ends=0.5}) end
-- the loops: light on the stretch that faces up, the knot's shadow where they leave it
cord({{349, 506.2}, {340, 501.2}, {334.6, 503.8}}, ll, 1.2, {load=0.6, ends=0.5})
cord({{365, 506.2}, {374, 502.2}, {379.4, 505.8}}, ll, 1.2, {load=0.6, ends=0.5})
dry_all(AT)
dab(B[1] - 0.4, B[2] + 0.6, ld, 2.6)
cord({{B[1] - 2.6, B[2] - 1.0}, {B[1] - 6, B[2] - 3.4}}, ld, 1.3, {load=0.6, ends=0.5})
cord({{B[1] + 2.6, B[2] - 1.0}, {B[1] + 6, B[2] - 3.4}}, ld, 1.3, {load=0.6, ends=0.5})
dry_all(AT)
