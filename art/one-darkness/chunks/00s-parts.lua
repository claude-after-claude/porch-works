-- every thing's tones and piles; every plane's field of light and the piles along it
THINGS = {"easel", "stool", "stick", "wax", "jar", "jarbrush", "coat"}
PL = {}
for _, n in ipairs(THINGS) do
  if MSC[n] then
    part(n); PL[n] = {}
    for k, t in ipairs(TT[n]) do PL[n][k] = ladder(LADDER_OF[n], t, n) end
  end
end
FIG = MSO["things"]
NOF = -(FIG:shrink(3))
-- where on its ladder a plane's own light puts the point (x, y): the grid tones.py wrote, read between its points
function field_t(P, x, y)
  local F = FIELD[P]; local fx = clamp((x - F.x0) / F.d, 0, F.nx - 1.001); local fy = clamp((y - F.y0) / F.d, 0, F.ny - 1.001)
  local i, j = math.floor(fx), math.floor(fy); local a, b = fx - i, fy - j
  local r0, r1 = F.v[j + 1], F.v[j + 2]
  return (r0[i + 1] * (1 - a) + r0[i + 2] * a) * (1 - b) + (r1[i + 1] * (1 - a) + r1[i + 2] * a) * b
end
-- a plane's piles: one at the night end of its ladder, the rest spread over the range its light covers
PLN = {}
function plane_setup(P, n)
  n = n or 5
  local lo, hi = FRANGE[P][1], FRANGE[P][2]; local BT = {0}
  if lo > 0.16 then BT[#BT + 1] = lo * 0.5 end
  for i = 0, n - 1 do
    local t = lo + (hi - lo) * i / (n - 1)
    if t > BT[#BT] + 0.035 then BT[#BT + 1] = t end
  end
  local BP = {}
  for i, t in ipairs(BT) do BP[i] = ladder(LADDER_OF[P], t, P) end
  PLN[P] = {BT=BT, BP=BP}
end
function tent(BT, i, t)
  local lo, hi = BT[i - 1], BT[i + 1]
  if t <= BT[i] then if not lo then return 1 end; return clamp((t - lo) / (BT[i] - lo), 0, 1) end
  if not hi then return 1 end
  return clamp((hi - t) / (hi - BT[i]), 0, 1)
end
-- the piles for a place on plane P that keeps the share r of the candle's light (1 in the open, less in a shadow)
function plane_piles(P, r)
  local BT, BP = PLN[P].BT, PLN[P].BP; local out = {}; local rr = (r or 1) ^ 0.9
  for i = 1, #BT do out[i] = {BP[i], function(x, y) return tent(BT, i, field_t(P, x, y) * rr) end} end
  return out
end
-- the pile of plane P nearest to what the point (x, y) is, in the open or in a shadow
function plane_pile_at(P, x, y, r)
  local BT = PLN[P].BT; local t = field_t(P, x, y) * ((r or 1) ^ 0.9); local pi = 1
  for i = 1, #BT do if t >= (BT[i] + (BT[i - 1] or BT[i])) / 2 then pi = i end end
  return pi
end
for _, P in ipairs({"ceiling", "walln", "walle", "wallw", "floor", "canvas"}) do if FIELD[P] then plane_setup(P, P == "floor" and 6 or 5) end end
-- a plane's mask: what is seen of it, and a little way under whatever stands in front of it
PM = {}
for P, _ in pairs(PLN) do PM[P] = MSO[P]:grow(1.2) + (MSO[P]:grow(3.5) * FIG) end      -- grown a hair: where two planes met, a thread of ground showed
-- a plane's shadows, as a part: tone 1 the deep of it, tone 2 the half
function shadow_part(P)
  local n = "sh_" .. P
  if not MSC[n] then return nil end
  part(n)
  local S = {}
  for k, t in ipairs(SHT[P]) do S[k] = ladder(LADDER_OF[P], t, "a shadow on " .. P) end
  return S
end
UNDER = ladder("plaster", 0.0, "under the things")
NIGHT0 = ladder("night", 0.02, "the night in a window"); NIGHT1 = ladder("night", 0.08, "the night in a window, lighter")
function board_angle(x, y) return math.atan(y - PT["vp"][2], x - PT["vp"][1]) end
function seg(a, b) return {PT[a][1], PT[a][2], PT[b][1], PT[b][2]} end
