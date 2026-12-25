-- THE CHAIRS, drawn with the brush. Under each, its dark shape laid flat a hair inside its edges; over that, every
-- member of it as strokes along its length: a dark one, and a lighter one on the side toward the sky. Nothing ruled.
-- Then the dew: broken pale touches along every top, and a few beads. On the far chair's rail a hand's width of it
-- is gone, at the end toward me, where they held on to get up.
palette{scrape={LAP, WALL_L}}
WOOD_D = pile{{"bone black", 2}, {"raw umber", 1}, {"cobalt blue", 0.3}, name="wood, dark"}                                 -- 33,31,26
WOOD_W = pile{{"lead white", 1.2}, {"bone black", 2}, {"raw umber", 0.9}, {"cobalt blue", 0.25}, name="wood, toward the sky"}  -- 53,54,56
WOOD_T = pile{{"lead white", 6.5}, {"bone black", 0.9}, {"cobalt blue", 0.5}, {"raw umber", 0.4}, name="wood, dew on top"}    -- 101,112,127
BEAD = pile{{"lead white", 9}, {"cobalt blue", 0.3}, {"bone black", 0.25}, name="a bead of dew"}
function paint_chair(n, at, wipe)
  local c = CH[n]
  local wood = c.wood_dark + c.wood_west + c.wood_top
  lay(wood:shrink(1.3), WOOD_D, {w=4, angle=UP, jitter=0.25, length={12, 50}, cov=3, mj=0.03})
  dry_all(at)
  local k = 0
  for _, m in ipairs(MEMBERS) do if m.chair == n then
    k = k + 1
    local w = m.w
    local bands
    if m.orient == "v" then
      bands = w > 7 and {{-0.22 * m.west, WOOD_D, 0.62 * w}, {0.24 * m.west, WOOD_W, 0.48 * w}} or {{0, WOOD_D, w}}
      member(m.a, m.b, w, w, bands, {bow=(k % 2 == 0 and 1 or -1) * math.min(2.2, w * 0.12), wander=0.7, phase=k})
    elseif m.orient == "y" then
      bands = w > 7 and {{0, WOOD_W, 0.92 * w}, {0.33 * m.down, WOOD_D, 0.34 * w}} or {{0, WOOD_W, w}}
      member(m.a, m.b, w, w, bands, {bow=(k % 2 == 0 and 0.8 or -0.8), wander=0.6, phase=k})
    else
      member(m.a, m.b, w, w, {{0, WOOD_D, 0.95 * w}}, {bow=(k % 2 == 0 and 0.8 or -0.8), wander=0.6, phase=k})
    end
    if k % 4 == 0 then dry_all(at) end
  end end
  dry_all(at)
  -- the seat board's top, over the legs that come up under it
  lay(SEAT_TOP[n], WOOD_D, {w=4, angle=floor_angle, jitter=0.2, length={12, 40}, cov=2.6})
  dry_all(at)
  -- the dew along every top: broken touches, twice, then beads
  local tops = c.wood_top:grow(0.6)
  if wipe then tops = tops - WIPE end
  for pass = 1, 2 do
    work(tops, {hand="detail", tool={kind="round", width=2.6, lay=1.8}, pile=WOOD_T, coverage=1.5, angle=function(x, y) return floor_angle(x, y) + UP end, angle_jitter=0.5, length={3, 11}, mix_jitter=0.06})
    dry_all(at)
  end
  work(tops, {hand="detail", tool={kind="round", width=1.8, point=0.4, lay=2.0}, pile=BEAD, coverage=0.22, angle=0, angle_jitter=1.5, length={1.2, 3}, mix_jitter=0.02})
  dry_all(at)
end
paint_chair("far", {{480, 520}, {600, 760}, {560, 660}}, true)
