-- THE WALL: dark-stained boards, lit head on by the whole western sky and so nearly even; the largest dark. A little
-- lighter low down where the pale boards give light back, darker behind each chair, which stands between it and the
-- sky. Each board is a shade lighter along its lower edge, where it stands proud, and the lap under the next is a
-- line a step darker, in the wall's own colour.
palette{scrape={SKY_T, SKY_M, SKY_L, GLOW}}
WALL_D = pile{{"bone black", 2}, {"cobalt blue", 0.3}, {"raw umber", 0.8}, {"lead white", 0.6}, name="wall, dark"}     -- 42,43,44
WALL_M = pile{{"lead white", 1.4}, {"bone black", 2}, {"cobalt blue", 0.35}, {"raw umber", 0.6}, name="wall"}          -- 51,54,58
WALL_L = pile{{"lead white", 2.2}, {"bone black", 1.8}, {"cobalt blue", 0.4}, {"raw umber", 0.5}, name="wall, light"}  -- 60,65,72
LAP = pile{{"bone black", 2}, {"cobalt blue", 0.3}, {"raw umber", 0.5}, {"lead white", 0.25}, name="lap"}             -- 34,35,36
BOARD = 0.135
local WN = noise{seed=31, octaves=3, period=260}
function wall_tone(px, py)
  local Y, Z = on_wall(px, py); if Y > 90 then return 0.5 end
  local t = 0.50 + 0.10 * smooth((Y - 1.5) / 5) + 0.10 * smooth((0.55 - Z) / 0.55)
  for _, c in ipairs{CUSHION_NEAR, CUSHION_FAR} do t = t - 0.30 * math.exp(-((Y - c.cy) / 0.36) ^ 2) * smooth((1.05 - Z) / 0.45) end
  local fr = (Z / BOARD) % 1
  local hb = math.sin(math.floor(Z / BOARD) * 78.233) * 43758.5453; hb = hb - math.floor(hb)
  t = t + 0.10 * (0.5 - fr) + 0.16 * (WN:at01(px, py) - 0.5) + 0.12 * (hb - 0.5)
  return clamp(t, 0, 1) end
function wall_angle(px, py) local Y, Z = on_wall(px, py); if Y > 90 then return 0 end
  local a, b = PW(0, Y, Z), PW(0, Y + 0.4, Z); return math.atan(b[2] - a[2], b[1] - a[1]) end
function wall_scale(px, py) local Y, Z = on_wall(px, py); if Y > 90 then return 1 end; return clamp(SC(0, Y, Z) / 420, 0.35, 1.6) end
lay(WALL, WALL_M, {w=8, angle=wall_angle, jitter=0.05, mj=0.04, length={40, 110}, cov=3, piles=piles3(WALL_D, WALL_M, WALL_L, wall_tone)})
dry_all{{200, 300}, {500, 300}, {100, 800}}
