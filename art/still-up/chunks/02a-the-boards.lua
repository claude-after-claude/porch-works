-- THE BOARDS: the door's light lies on them and fails with distance. It has no edge, so it is part of the plane: one
-- passage, five mixes weighted by how much light each place gets (FLOORT, worked out with nothing standing on the
-- boards); strokes run along the boards, from the wall toward the street. Left half here.
clear()
function floor_t(x, y)
  local F = FLOORT; local fx = clamp((x - F.x0) / F.d, 0, F.nx - 1.001); local fy = clamp((y - F.y0) / F.d, 0, F.ny - 1.001)
  local i, j = math.floor(fx), math.floor(fy); local a, b = fx - i, fy - j
  local r0, r1 = F.v[j + 1], F.v[j + 2]
  return (r0[i + 1] * (1 - a) + r0[i + 2] * a) * (1 - b) + (r1[i + 1] * (1 - a) + r1[i + 2] * a) * b
end
BT = {FNT, FNT + (1 - FNT) * 0.3, FNT + (1 - FNT) * 0.55, FNT + (1 - FNT) * 0.75, FNT + (1 - FNT) * 0.9, 1.0}; BP = {}; GP = {}
for i, t in ipairs(BT) do BP[i] = ladder("boards", t); GP[i] = ladder("boards", math.max(0.0, t - 0.15), "a gap between boards") end
function tent(i, t)
  local lo, hi = BT[i - 1], BT[i + 1]
  if t <= BT[i] then if not lo then return 1 end; return clamp((t - lo) / (BT[i] - lo), 0, 1) end
  if not hi then return 1 end
  return clamp((hi - t) / (hi - BT[i]), 0, 1)
end
-- the piles for a place that keeps the share r of the door's light (1 on the open boards, less in a shadow)
function floor_piles(r)
  local P = {}
  for i = 1, #BT do P[i] = {BP[i], function(x, y) return tent(i, FNT + (floor_t(x, y) - FNT) * r) end} end
  return P
end
BPILES = floor_piles(1)
BOARDS = BOARDS_POLY * (-(FIG:shrink(3.5)))
BOARD_AT = {{500, 640}, {120, 700}, {880, 760}, {500, 780}, {320, 760}, {700, 700}}
BOPT = {w=9, angle=board_angle, jitter=0.04, length={14, 38}, mj=0.02, piles=BPILES, at=BOARD_AT}
lay(BOARDS * rect(0, 0, 500, 800), BP[3], BOPT)
