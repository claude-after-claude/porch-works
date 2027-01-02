-- THE CUSHIONS. One cloth, a dull ochre. Their sides stand upright and take no dew, so they are the same on both.
-- THE FAR ONE was sat on for ten minutes. It is still warm, so it is dry: darker than the other, matte, the colour it
-- was by day, and hollowed where the weight was, the hollow a little dark on the side turned from the sky.
SIDE_S = pile{{"yellow ochre", 0.6}, {"raw umber", 2}, {"bone black", 3}, name="cushion side, toward me"}                     -- about 52,44,38
SIDE_W = pile{{"yellow ochre", 1}, {"raw umber", 2}, {"bone black", 2.4}, name="cushion side, west"}                        -- 73,62,52
FARC_D = pile{{"yellow ochre", 0.7}, {"raw umber", 2}, {"bone black", 2.8}, {"burnt sienna", 0.25}, name="warm cushion, hollow"}   -- about 58,47,40
FARC = pile{{"yellow ochre", 1.4}, {"raw umber", 2}, {"bone black", 1.6}, {"lead white", 0.3}, {"burnt sienna", 0.15}, name="warm cushion"}  -- about 96,78,64
FARC_L = pile{{"yellow ochre", 2.2}, {"raw umber", 1.6}, {"bone black", 0.9}, {"lead white", 0.5}, {"burnt sienna", 0.2}, name="warm cushion, its rim"}  -- 126,100,79
function cushion_masks(n)
  local c = CH[n]
  local all = (c.cush_top + c.cush_west + c.cush_dark)
  local round = all:shrink(7):grow(7)
  local top = c.cush_top:shrink(5):grow(7) * round
  local west = (c.cush_west:grow(1.2) * round) - top
  local south = round - top - west
  return round, top, west, south
end
function edge_in(u, v) return math.min(u, 1 - u, (1 - math.abs(v)) / 2) end      -- 0 at the cushion's border, 0.5 at its middle
DARKG = pile{{"raw umber", 2}, {"bone black", 1}, {"burnt sienna", 0.3}, medium=0.7, name="a brown shadow, thin"}
function cushion_pt(C, u, v) local lx, ly = C.x0 + u * (C.x1 - C.x0), v * C.hw; local ca, sa = math.cos(C.a), math.sin(C.a)
  return PW(C.cx + lx * ca - ly * sa, C.cy + lx * sa + ly * ca, C.z) end
do
  local C = CUSHION_FAR
  local round, top, west, south = cushion_masks("far")
  local mid = PW(C.cx, C.cy, C.z)
  lay(south, SIDE_S, {w=3, angle=0.1, jitter=0.2, length={10, 40}, cov=3})
  lay(west, SIDE_W, {w=3, angle=0.5, jitter=0.2, length={10, 40}, cov=3})
  -- the hollow where the weight was: darker in it, darkest on the slope turned from the sky; the cloth pushed up
  -- round it a little lighter; four folds pulled toward the corners; the border turning down
  local LW, LH = C.x1 - C.x0, C.hw
  local FOLDS = {{{0.72, -0.38}, {0.92, -0.84}}, {{0.74, 0.38}, {0.93, 0.80}}, {{0.30, -0.42}, {0.12, -0.84}}, {{0.29, 0.44}, {0.13, 0.80}}}
  local function fold(u, v)
    local best = 0
    for _, f in ipairs(FOLDS) do
      local ax, ay, bx, by = f[1][1] * LW, f[1][2] * LH, f[2][1] * LW, f[2][2] * LH
      local px, py = u * LW, v * LH
      local k = clamp(((px - ax) * (bx - ax) + (py - ay) * (by - ay)) / ((bx - ax) ^ 2 + (by - ay) ^ 2), 0, 1)
      local dx, dy = px - (ax + k * (bx - ax)), py - (ay + k * (by - ay))
      local w = math.exp(-(dx * dx + dy * dy) / (0.010 ^ 2)) * (1 - 0.7 * k)
      if w > best then best = w end
    end
    return best end
  local function tone(px, py)
    local u, v = on_cushion(C, px, py)
    local du, dv = (u - 0.52) / 0.27, v / 0.52
    local r = math.sqrt(du * du + dv * dv); local g = math.exp(-r * r)
    local t = 0.58 - 0.38 * g ^ 1.1 * (1 + 0.5 * clamp(du, -1, 1))
    t = t + 0.20 * math.exp(-((r - 1.35) / 0.4) ^ 2)
    t = t - 0.36 * fold(u, v)
    t = t - 0.30 * (1 - smooth(edge_in(u, v) / 0.07))
    return clamp(t, 0, 1) end
  for pass = 1, 3 do
    work(top, {hand="body", tool={kind="filbert", width=3.0, lay=1.8}, piles=piles3(FARC_D, FARC, FARC_L, tone), pile=FARC, coverage=2.8, clip=true, angle=floor_angle, angle_jitter=0.7, length={5, 14}, mix_jitter=0.008, fill=true})
    dry_all{{mid[1], mid[2]}}
  end
  blend((top:grow(2.5) - top:shrink(3)) * round, {angle=floor_angle})          -- the top turns over into the sides
  dry_all{{mid[1], mid[2]}}
end
