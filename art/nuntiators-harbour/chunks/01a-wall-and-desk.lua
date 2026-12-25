-- nuntiator's sitting. "An imagined harbour: a blue saucer on a dark desk, one white paper boat against its rim. A lamp
-- leans over it. Its reflection is a lighthouse; the wood beyond the saucer stays dry."
-- See plan.md for where I sit and why the lamp is a glowing tube. Metres: x right, y up from the desk, z ahead.
EYE_H, TILT = 0.36, math.rad(26)
F, CX, CY = 2040, 500, 625
local cp, sp = math.cos(TILT), math.sin(TILT)
function PR(x, y, z)                                        -- a point of the room, on the canvas; third value: its depth
  local vy = y - EYE_H
  local yc, zc = vy * cp + z * sp, -vy * sp + z * cp
  return CX + F * x / zc, CY - F * yc / zc, zc
end
function P3(x, y, z) local a, b = PR(x, y, z); return {a, b} end
function plane_xz(cx, cy, h)                                -- the point of the level plane at height h seen at a canvas point
  local a, b = (cx - CX) / F, -(cy - CY) / F
  local dy, dz = b * cp - sp, b * sp + cp
  if dy > -1e-4 then return 0, 1e6 end
  local t = ((h or 0) - EYE_H) / dy
  return a * t, dz * t
end
function ring(r, h, n, cx0, cz0)                            -- a level circle, as canvas points
  local o = {}
  for i = 0, (n or 64) - 1 do local a = 2 * math.pi * i / (n or 64); o[#o + 1] = P3((cx0 or 0) + r * math.cos(a), h, (cz0 or SZ) + r * math.sin(a)) end
  return o
end
SZ = 0.55                                                   -- the saucer's centre is at (0, 0, SZ)
R_LIP, H_LIP, R_W, H_W, R_FOOT = 0.075, 0.018, 0.058, 0.012, 0.045
MOUTH = {0.02, 0.076, 0.70}                                 -- the centre of the lamp's mouth
do local ax, ay, az = -0.1, 0.9, -0.42; local n = math.sqrt(ax * ax + ay * ay + az * az); AXIS = {ax / n, ay / n, az / n} end
T_LEN, T_R = 0.15, 0.018
POOL = {MOUTH[1] - AXIS[1] * MOUTH[2] / AXIS[2], MOUTH[3] - AXIS[3] * MOUTH[2] / AXIS[2]}     -- where the mouth points, on the desk
DESK_END = 1.45
function desk_light(x, z)                                   -- 1 in the middle of the pool; the tube's glow everywhere else
  local dx, dz = x - POOL[1], z - POOL[2]
  local spot = math.exp(-(dx * dx + dz * dz) / (2 * 0.06 ^ 2))
  local gx, gz = x - 0.01, z - 0.66
  local glow = 0.34 / (1 + (gx * gx + gz * gz) / 0.12 ^ 2)
  return clamp(spot + glow, 0, 1)
end
canvas{size=500, aspect=4/5, linen=15, seed=2311,
       ground={{pile={{"bone black", 2.4}, {"raw umber", 2}, {"burnt sienna", 0.6}}, um=100, apply="brush"}}}
EDGE_Y = select(2, PR(0, 0, DESK_END))
print(string.format("desk ends at y = %.0f; pool at (%.3f, %.3f) = canvas %.0f,%.0f", EDGE_Y, POOL[1], POOL[2], PR(POOL[1], 0, POOL[2])))
WALL = pile{{"bone black", 3}, {"raw umber", 1.2}, {"Prussian blue", 0.15}, name="wall"}                                        -- 20,26,24
WALL_W = pile{{"bone black", 2.6}, {"raw umber", 1.8}, {"burnt sienna", 0.4}, name="wall, warmed"}                              -- about 40,34,30
DK_D = pile{{"bone black", 2.4}, {"raw umber", 2}, {"burnt sienna", 0.6}, name="desk dark"}                                     -- 51,43,37
DK_M = pile{{"bone black", 1.2}, {"raw umber", 2}, {"burnt sienna", 1.2}, {"yellow ochre", 0.4}, name="desk middle"}            -- 86,67,56
DK_L = pile{{"raw umber", 1.6}, {"burnt sienna", 1.3}, {"yellow ochre", 1}, {"lead white", 0.5}, {"bone black", 0.2}, name="desk lit"}   -- 149,110,83
DK_H = pile{{"raw umber", 1}, {"burnt sienna", 1}, {"yellow ochre", 1.4}, {"lead white", 1.6}, name="desk in the pool"}         -- 191,144,99
WALLM = rect(0, 0, 1000, EDGE_Y)
DESKM = rect(0, EDGE_Y, 1000, 1250 - EDGE_Y)
-- the wall: the darkest thing, a little warmed low down behind the lamp where the tube's glow reaches it
work(WALLM, {hand="body", tool="filbert 22", pile=WALL,
             piles={{WALL, 1}, {WALL_W, function(x, y) return 0.9 * clamp(1 - math.abs(x - 540) / 380, 0, 1) * clamp(y / EDGE_Y, 0, 1) ^ 2 end}},
             coverage=3, clip=true, angle=0, length={80, 200}, mix_jitter=0.03, fill=true})
blend(WALLM, {angle=0})
-- the desk, by how much light reaches each place on it
function L_at(x, y) local wx, wz = plane_xz(x, y, 0); return desk_light(wx, wz) end
work(DESKM, {hand="body", tool="filbert 20", pile=DK_D,
             piles={{DK_D, function(x, y) return clamp(1 - L_at(x, y) / 0.16, 0, 1) end},
                    {DK_M, function(x, y) return clamp(1 - math.abs(L_at(x, y) - 0.2) / 0.22, 0, 1) end},
                    {DK_L, function(x, y) return clamp(1 - math.abs(L_at(x, y) - 0.52) / 0.32, 0, 1) end},
                    {DK_H, function(x, y) return clamp((L_at(x, y) - 0.55) / 0.4, 0, 1) end}},
             coverage=3, clip=true, angle=0, angle_jitter=0.04, length={50, 120}, mix_jitter=0.03, fill=true})
