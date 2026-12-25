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
-- SECOND BUILD. muse (words.txt, 28 Nov): the pencil "is held, by my right hand, which is almost entirely out of the
-- picture in the dark at the bottom-right"; "a ring of dark wood all round the paper, widest at the near edge where my
-- arms have worn it pale"; the map "smaller than the table and pinned a little crooked, one corner curling up out of
-- the light"; the lamp "a bare bulb on a cord, painful to look at from above, so what you made black is really white
-- glare"; "the middle burns out almost white, so the harbour can be read, but the town behind is already
-- half-guesswork in shadow"; seven pins.
-- So: no shade. A bare bulb 42 cm above the sheet. Its light falls off as a bare bulb's does, fast.
canvas{size=500, aspect=4/5, linen=15, seed=1127,
       ground={{pile={{"bone black", 2.5}, {"raw umber", 2}, {"burnt sienna", 0.3}, {"lead white", 0.3}}, um=100, apply="brush"}}}
F, PIT, CY = 700, math.rad(32), 1250 * 0.47
EYE = {0.0, -1.25, 1.55}
RT, TZ, RW, RMAP = 1.0, 0.76, 2.3, 0.93
LAMP = {0.0, 0.07, 1.18}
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
  return math.min(1.6, 0.24 * cos / r2)
end
function L(px, py) local x, y = on_table(px, py); if not x then return 0 end; return lit(x, y, TZ) end
function TP(x, y, h) return proj(x, y, TZ + (h or 0)) end
function circle(r, z, n) local t = {}; for i = 0, (n or 96) - 1 do local a = i / (n or 96) * 2 * math.pi; t[#t + 1] = proj(r * math.sin(a), r * math.cos(a), z) end; return t end
tablem = poly(circle(RT, TZ))
-- the sheet: 132 by 108 cm, its middle 10 cm beyond the table's, turned 6 degrees
SHC, SHW, SHH, SHR = {0.0, 0.10}, 0.66, 0.54, math.rad(6)
function SH(u, v, h) local c, s = math.cos(SHR), math.sin(SHR); return TP(SHC[1] + u * c - v * s, SHC[2] + u * s + v * c, h) end
function in_sheet(x, y) local c, s = math.cos(SHR), math.sin(SHR); local dx, dy = x - SHC[1], y - SHC[2]
  return math.abs(dx * c + dy * s) < SHW - 0.01 and math.abs(-dx * s + dy * c) < SHH - 0.01 end
mapm = poly{SH(-SHW, -SHH), SH(SHW, -SHH), SH(SHW, SHH), SH(-SHW, SHH)}
-- what the wall gets: the bulb itself now, weakly, at 2.3 m; strongest at the bulb's height and straight across from me
function spill(a, z) return clamp(1.1 * clamp(1 - math.abs(a) / 95, 0, 1) * clamp(1 - math.abs(z - 1.15) / 1.5, 0, 1), 0, 1) end
-- and round the bulb itself, as I see it against the wall, the wall is lit by its glare: the glow is in the wall's own
-- tones, not a veil over them
BULB = proj(LAMP[1], LAMP[2], LAMP[3])
function near_bulb(px, py) local dx, dy = (px - BULB[1]) / 105, (py - BULB[2]) / 90; return math.exp(-(dx * dx + dy * dy)) end
function G(px, py) local a, z = on_wall(px, py); return clamp(spill(a, z) + 1.1 * near_bulb(px, py), 0, 1.6) end
function dry_all(pts) local n = 0; local wet = true
  while wet and n < 400 do wet = false; for _, p in ipairs(pts) do if drying(p[1], p[2]) ~= "dry" then wet = true end end; if wet then wait(2 * 24 * 60); n = n + 2 end end end
local c, nr, fr = TP(0, 0), TP(0, -RT), TP(0, RT)
print(string.format("table centre %.0f,%.0f  near rim %.0f  far rim %.0f", c[1], c[2], nr[2], fr[2]))
