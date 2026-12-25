-- My own sitting (words.txt). "A table by a window, a little after first light. Nobody at it."
-- I sit at it: eye 45 cm above the top, looking down 40 degrees. The window is to my left and a little behind me, so
-- the light comes in low across the table, travelling right and slightly away, and stops along a slanting line where
-- the window's head cuts it off: left of that line the dust is lit, right of it the table is still in the night.
-- Metres: x right, y up from the table, z ahead.
EYE_H, TILT = 0.45, math.rad(40)
F, CX, CY = 1150, 500, 400
local cp, sp = math.cos(TILT), math.sin(TILT)
function PR(x, y, z)
  local vy = y - EYE_H
  local yc, zc = vy * cp + z * sp, -vy * sp + z * cp
  return CX + F * x / zc, CY - F * yc / zc, zc
end
function P3(x, y, z) local a, b = PR(x, y, z); return {a, b} end
function plane_xz(cx, cy, h)
  local a, b = (cx - CX) / F, -(cy - CY) / F
  local dy, dz = b * cp - sp, b * sp + cp
  if dy > -1e-4 then return 0, 1e6 end
  local t = ((h or 0) - EYE_H) / dy
  return a * t, dz * t
end
function quad(cx0, cz0, w, d, rot, h)                      -- a rectangle lying on the table (or h above it), as canvas points
  local c, s = math.cos(rot), math.sin(rot); local o = {}
  for _, k in ipairs{{-1, -1}, {1, -1}, {1, 1}, {-1, 1}} do
    local u, v = k[1] * w / 2, k[2] * d / 2
    o[#o + 1] = P3(cx0 + u * c - v * s, h or 0, cz0 + u * s + v * c)
  end
  return o
end
TABLE_END = 0.95
LDIR = {0.94, 0.33}                                        -- the way the light travels over the table; it comes in 15 degrees above it
function lit(x, z)                                         -- 1 in the light, 0 in the night, soft between
  local xe = 0.36 - 0.353 * (z - 0.27)
  return clamp((xe - x) / 0.06 + 0.5, 0, 1)
end
function lit_at(cx, cy) local x, z = plane_xz(cx, cy, 0); return lit(x, z) * clamp(1.05 - 0.25 * (x + 0.3), 0.8, 1) end
canvas{size=500, aspect=5/4, linen=15, seed=7272,
       ground={{pile={{"bone black", 2}, {"raw umber", 2}, {"lead white", 0.9}, {"burnt sienna", 0.2}, {"yellow ochre", 0.2}}, um=100, apply="brush"}}}
EDGE_Y = select(2, PR(0, 0, TABLE_END))
ROOM = pile{{"bone black", 3}, {"raw umber", 1.2}, {"Prussian blue", 0.15}, name="room"}                                              -- 20,26,24
DUST_N = pile{{"bone black", 2}, {"raw umber", 2}, {"burnt sienna", 0.2}, {"lead white", 1}, {"yellow ochre", 0.2}, name="dust, night"}   -- 71,62,58
DUST_M = pile{{"lead white", 2.4}, {"raw umber", 1.2}, {"bone black", 0.5}, {"yellow ochre", 0.9}, {"burnt sienna", 0.15}, name="dust, between"}
DUST_L = pile{{"lead white", 5}, {"raw umber", 0.6}, {"bone black", 0.12}, {"yellow ochre", 1.4}, {"burnt sienna", 0.2}, {"Naples yellow", 0.3}, name="dust, lit"}
-- (The first dust was white and umber, which is mauve, and the morning looked like an evening: attempts/p1.png.)
ROOMM = rect(0, 0, 1000, EDGE_Y)
TABLEM = rect(0, EDGE_Y, 1000, 800 - EDGE_Y)
work(ROOMM, {hand="body", tool="filbert 20", pile=ROOM, coverage=3, clip=true, angle=0, length={80, 200}, fill=true})
work(TABLEM, {hand="body", tool="filbert 18", pile=DUST_N,
              piles={{DUST_N, function(x, y) return clamp(1 - lit_at(x, y) * 2, 0, 1) end},
                     {DUST_M, function(x, y) return clamp(1 - math.abs(lit_at(x, y) - 0.5) * 2, 0, 1) end},
                     {DUST_L, function(x, y) return clamp(lit_at(x, y) * 2 - 1, 0, 1) end}},
              coverage=3, clip=true, angle=0.34, angle_jitter=0.05, length={60, 150}, mix_jitter=0.03, fill=true})
