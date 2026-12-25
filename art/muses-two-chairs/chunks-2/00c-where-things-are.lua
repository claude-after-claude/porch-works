-- the eye, and the way from a point of the canvas back to the boards, the wall, or a cushion's top
function PW(x, y, z) local dx, dy, dz = x - EX, y - EY, z - EZ
  local zc = dx * FV[1] + dy * FV[2] + dz * FV[3]
  return {500 + F * (dx * RV[1] + dy * RV[2] + dz * RV[3]) / zc, PY - F * (dx * UV[1] + dy * UV[2] + dz * UV[3]) / zc} end
function SC(x, y, z) return F / ((x - EX) * FV[1] + (y - EY) * FV[2] + (z - EZ) * FV[3]) end      -- canvas units per metre there
local function ray(px, py) local a, b = (px - 500) / F, (PY - py) / F
  return FV[1] + RV[1] * a + UV[1] * b, FV[2] + RV[2] * a + UV[2] * b, FV[3] + RV[3] * a + UV[3] * b end
function on_floor(px, py, z) z = z or 0; local dx, dy, dz = ray(px, py); if dz > -1e-4 then return 99, 99 end
  local s = (z - EZ) / dz; return EX + s * dx, EY + s * dy end
function on_wall(px, py) local dx, dy, dz = ray(px, py); if dx > -1e-4 then return 99, 99 end
  local s = -EX / dx; return EY + s * dy, EZ + s * dz end
function on_cushion(c, px, py)          -- the cushion's own u (0 at its back, 1 at its front) and v (-1 my side, 1 the far side)
  local X, Y = on_floor(px, py, c.z); local ca, sa = math.cos(c.a), math.sin(c.a)
  local lx, ly = (X - c.cx) * ca + (Y - c.cy) * sa, -(X - c.cx) * sa + (Y - c.cy) * ca
  return (lx - c.x0) / (c.x1 - c.x0), ly / c.hw, X, Y end
function floor_angle(px, py) local X, Y = on_floor(px, py); if X > 90 then return 0 end
  local a, b = PW(X, Y, 0), PW(X + 0.3, Y, 0); return math.atan(b[2] - a[2], b[1] - a[1]) end
function floor_scale(px, py) local X, Y = on_floor(px, py); if X > 90 then return 1 end; return clamp(SC(X, Y, 0) / 420, 0.35, 1.7) end
FLOOR = poly(FLOOR_PTS) * rect(0, 0, 1000, H)
WALL = poly(WALL_PTS) * rect(0, 0, 1000, H)
BEYOND = rect(0, 0, 1000, H) - FLOOR - WALL
-- every seen face of both chairs, far to near: what a nearer part covers is taken out of what lies behind it
local NONE = rect(0, 0, 0, 0)
CH = {}
for _, n in ipairs{"far", "near"} do CH[n] = {sil=NONE, wood_top=NONE, wood_west=NONE, wood_dark=NONE, cush_top=NONE, cush_west=NONE, cush_dark=NONE} end
ALLSIL = NONE
for _, part in ipairs(PARTS) do
  local sil = NONE
  for _, fc in ipairs(part.faces) do sil = sil + poly(fc.pts) end
  for _, n in ipairs{"far", "near"} do for k, m in pairs(CH[n]) do if k ~= "sil" then CH[n][k] = m - sil end end end
  local c = CH[part.chair]
  for _, fc in ipairs(part.faces) do local k = (part.kind == "cushion" and "cush_" or "wood_") .. fc.cls; c[k] = c[k] + poly(fc.pts) end
  c.sil = c.sil + sil; ALLSIL = ALLSIL + sil
end
SEAT_TOP = {}
for _, part in ipairs(PARTS) do if part.name == "seat" then for _, fc in ipairs(part.faces) do if fc.cls == "top" then SEAT_TOP[part.chair] = poly(fc.pts) end end end end
WIPE = poly(WIPE_PTS):grow(1.2)
-- where each chair stands on the boards: its middle, how it is turned
function footprint(c, X, Y, grow)       -- 0 inside the chair's square on the floor, growing to 1 a hand's width outside it
  local ca, sa = math.cos(c.a), math.sin(c.a)
  local lx, ly = (X - c.cx) * ca + (Y - c.cy) * sa, -(X - c.cx) * sa + (Y - c.cy) * ca
  local dx, dy = math.max(0, math.abs(lx + 0.03) - 0.23), math.max(0, math.abs(ly) - 0.22)
  return clamp(math.sqrt(dx * dx + dy * dy) / grow, 0, 1) end
print(string.format("H %.0f horizon %.0f; floor %.0f wall %.0f beyond %.0f; far sil %.0f near sil %.0f; cushion tops %.0f %.0f",
  H, HZ, FLOOR:area(), WALL:area(), BEYOND:area(), CH.far.sil:area(), CH.near.sil:area(), CH.far.cush_top:area(), CH.near.cush_top:area()))
