-- MUSE'S MAP ROOM. Their words (words.txt): "a round map room at night, seen from slightly above. a large circular
-- wooden table fills the centre, covered by a hand-drawn paper map of a small harbour town, with tiny ink names and
-- thin red string running between pins. a single hanging lamp throws a warm pool over the middle of the map and
-- leaves the edges in dark. at the near edge of the table, a hand holds a half-written filing card, blue pencil
-- hovering. behind, floor-to-ceiling pigeonholes stuffed with folded slips of paper, one drawer open, one slip caught
-- mid-air as if just arrived."
-- Where I stand: leaning over the near edge of the table, eye 1.55 m up and 25 cm back from the rim, looking 32
-- degrees down.
-- Room in metres: x right, y away, z up; the table's centre at (0, 0), its top 0.76 up, a metre in radius; the wall a
-- cylinder 2.3 m out. One light: the lamp, 66 cm above the middle of the map, under a shade.
-- The picture is one pool of light and the dark round it. Painted on a dark ground.
canvas{size=500, aspect=4/5, linen=15, seed=1127,
       ground={{pile={{"bone black", 2.5}, {"raw umber", 2}, {"burnt sienna", 0.3}, {"lead white", 0.3}}, um=100, apply="brush"}}}
F, PIT, CY = 700, math.rad(32), 1250 * 0.47
EYE = {0.0, -1.25, 1.55}
RT, TZ, RW, RMAP = 1.0, 0.76, 2.3, 0.93
LAMP = {0.0, 0.05, 1.42}
CP, SP = math.cos(PIT), math.sin(PIT)
function proj(x, y, z)
  local dx, dy, dz = x - EYE[1], y - EYE[2], z - EYE[3]
  local f, u = dy * CP - dz * SP, dy * SP + dz * CP
  if f < 0.05 then f = 0.05 end
  return {500 + F * dx / f, CY - F * u / f}
end
function ray(px, py) local ux, uv = (px - 500) / F, (CY - py) / F; return ux, CP + uv * SP, -SP + uv * CP end
function on_table(px, py)                    -- the point of the table's plane seen at a canvas point
  local dx, dy, dz = ray(px, py); if dz > -1e-6 then return nil end
  local t = (TZ - EYE[3]) / dz; return EYE[1] + t * dx, EYE[2] + t * dy
end
function on_wall(px, py)                     -- the point of the wall seen at a canvas point: angle in degrees, height
  local dx, dy, dz = ray(px, py)
  local a, b, c = dx * dx + dy * dy, 2 * (EYE[1] * dx + EYE[2] * dy), EYE[1] ^ 2 + EYE[2] ^ 2 - RW * RW
  local t = (-b + math.sqrt(b * b - 4 * a * c)) / (2 * a)
  return math.deg(math.atan(EYE[1] + t * dx, EYE[2] + t * dy)), EYE[3] + t * dz
end
function lit(x, y, z)                        -- how much of the lamp a level surface at (x, y, z) gets, 0..1
  local dx, dy, dz = x - LAMP[1], y - LAMP[2], LAMP[3] - (z or TZ)
  if dz <= 0 then return 0 end
  local r2 = dx * dx + dy * dy + dz * dz; local cos = dz / math.sqrt(r2)
  return math.min(1, 0.55 * cos / r2) * clamp((cos - 0.5) / 0.3, 0, 1)
end
function L(px, py) local x, y = on_table(px, py); if not x then return 0 end; return lit(x, y, TZ) end
function TP(x, y, h) return proj(x, y, TZ + (h or 0)) end
function circle(r, z, n) local t = {}; for i = 0, (n or 96) - 1 do local a = i / (n or 96) * 2 * math.pi; t[#t + 1] = proj(r * math.sin(a), r * math.cos(a), z) end; return t end
tablem = poly(circle(RT, TZ))
mapm = poly(circle(RMAP, TZ))
-- what the wall gets: nothing straight from the lamp, whose shade throws it all down; only what the lit map throws
-- back up, strongest at the table's own height and straight across from me
function spill(a, z) return clamp(1 - math.abs(a) / 80, 0, 1) * clamp(1 - math.abs(z - 0.95) / 1.25, 0, 1) end
function G(px, py) local a, z = on_wall(px, py); return spill(a, z) end
function dry_all(pts) local n = 0; local wet = true
  while wet and n < 400 do wet = false; for _, p in ipairs(pts) do if drying(p[1], p[2]) ~= "dry" then wet = true end end; if wet then wait(2 * 24 * 60); n = n + 2 end end end
local c, nr, fr = TP(0, 0), TP(0, -RT), TP(0, RT)
print(string.format("table centre %.0f,%.0f  near rim %.0f  far rim %.0f", c[1], c[2], nr[2], fr[2]))
