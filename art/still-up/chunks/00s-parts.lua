-- every part's tones, its piles, and what stops where
PARTS = {"shadow", "hallfloor", "hallfar", "stairside", "riser", "tread", "mat", "chairA", "chairB", "coat", "jeans", "shoes", "tee", "shirt", "head", "hands", "hair", "beard", "cup"}
PL = {}
for _, n in ipairs(PARTS) do
  if MSC[n] then
    part(n); PL[n] = {}
    for k, t in ipairs(TT[n]) do
      local tt = t
      if n == "mat" then PL[n][k] = ladder("wood", 0.5, "the mat")              -- a brown mat, however near the lamp
      else PL[n][k] = ladder(LADDER_OF[n], tt, n) end
    end
  end
end
FIG = MSO["coat"] + MSO["chairA"] + MSO["chairB"] + MSO["cup"]
HIMPARTS = {"jeans", "shoes", "tee", "shirt", "head", "hands", "hair", "beard"}
HE_IS_HERE = MSC["shirt"] ~= nil                          -- the same steps paint the porch with his chair empty
if HE_IS_HERE then for _, n in ipairs(HIMPARTS) do FIG = FIG + MSO[n] end end
NOF = -(FIG:shrink(3))
DOOR_POLY = poly({PT["door_tl"], PT["door_tr"], PT["door_br"], PT["door_bl"]})
WALL = (WALL_POLY - DOOR_POLY) * NOF
NIGHT_M = (everywhere() - WALL_POLY - BOARDS_POLY) * NOF
W0 = ladder("wall", 0.15); W1 = ladder("wall", 0.42); WG = ladder("wallglow", 0.45)
NIGHT0 = ladder("night", 0.0); NIGHT1 = ladder("night", 0.35); YARD = ladder("night", 0.5)
ENVP = ladder("cup", 1.0, "the letter on the mat"); FLOWERP = mk{{"lead white", 4}, {"chrome yellow", 0.6}, {"yellow ochre", 1.2}, {"raw umber", 0.25}, name="the flower, yellow, in the night"}; LINING = ladder("coat", 0.0, "inside the coat"); CUPIN = ladder("hair", 0.0, "inside the cup")
UNDER = ladder("wall", 0.0, "under the figures")
function P2(a) return {PT[a][1], PT[a][2]} end
function seg(a, b) return {PT[a][1], PT[a][2], PT[b][1], PT[b][2]} end
function board_angle(x, y) return math.atan(y - PT["vp"][2], x - PT["vp"][1]) end
-- how near the door a point of the wall is: 1 at its edge, gone a hundred units off
DX0, DX1, DY0, DY1 = PT["door_tl"][1], PT["door_tr"][1], PT["door_tl"][2], PT["door_bl"][2]
function door_near(x, y)
  local dx = math.max(DX0 - x, 0, x - DX1); local dy = math.max(DY0 - y, 0, y - DY1)
  return math.exp(-math.sqrt(dx * dx + dy * dy) / 26)
end
