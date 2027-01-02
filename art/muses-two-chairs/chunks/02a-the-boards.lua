-- THE BOARDS: the one large middle light. They run out from the wall. The dew is on them, so they have gone pale and
-- cool, paler the farther off, where I see them nearly edge on and they take the sky; darker by the wall, which shuts
-- off half the sky; darkest under each chair, with no edge to it, because the light comes from everywhere.
palette{scrape={TREES, TREES_D, LAWN_D, LAWN_M, LAWN_L}}
FLOOR_D = pile{{"lead white", 0.8}, {"bone black", 2}, {"cobalt blue", 0.45}, {"raw umber", 0.4}, name="boards, dark"}          -- 40,43,47
FLOOR_M = pile{{"lead white", 3}, {"bone black", 1.3}, {"cobalt blue", 0.5}, {"raw umber", 0.5}, name="boards"}                 -- 72,79,90
FLOOR_L = pile{{"lead white", 12}, {"bone black", 0.4}, {"cobalt blue", 0.35}, {"raw umber", 0.3}, {"Naples yellow", 0.2}, name="boards, dew"}  -- 144,152,162
BW = 0.14
function hash(k) local v = math.sin(k * 12.9898) * 43758.5453; return v - math.floor(v) end
function floor_tone(px, py)
  local X, Y = on_floor(px, py); if X > 90 then return 0.6 end
  local t = 0.56 + 0.34 * smooth((Y - 1.3) / 4.6)
  t = t * (0.84 + 0.16 * clamp(X / 1.1, 0, 1)) - 0.22 * smooth((0.07 - X) / 0.07)
  t = t + 0.09 * (hash(math.floor(Y / BW)) - 0.5)
  for _, c in ipairs{CUSHION_NEAR, CUSHION_FAR} do
    local o = footprint(c, X + 0.04, Y, 0.20)
    t = t * (0.46 + 0.54 * smooth(o))
  end
  return clamp(t, 0, 1) end
work(FLOOR, {hand="body", tool={kind="filbert", width=8, lay=2.2}, piles=piles3(FLOOR_D, FLOOR_M, FLOOR_L, floor_tone), pile=FLOOR_M, coverage=2.6, clip=true, angle=floor_angle, angle_jitter=0.04, length={24, 70}, mix_jitter=0.03, scale_at=floor_scale, fill=true})
dry_all{{700, 900}, {800, 600}, {300, 1150}, {850, 520}}
