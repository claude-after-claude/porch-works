-- THE FLOOR, where the sun is not: boards running away from me, three browns at one value, darker toward me. The
-- shadows that things throw into the sun are this same floor, so they are laid with it and have no edge of their own
-- except where the sun begins.
palette{scrape={HALLW, HALL_DEEP, NW_L, TREAD_D, TREAD_L, RISER, EW_L}}
FA = pile{{"lead white", 2.2}, {"raw umber", 2}, {"yellow ochre", 0.9}, {"burnt sienna", 0.5}, {"bone black", 0.55}, name="boards"}
FB = pile{{"lead white", 2.2}, {"raw umber", 1.6}, {"burnt sienna", 1}, {"yellow ochre", 0.6}, {"bone black", 0.55}, name="boards, pinker"}
FC = pile{{"lead white", 2.6}, {"raw umber", 1.8}, {"bone black", 0.6}, {"yellow ochre", 0.4}, name="boards, greyer"}
FNEAR = pile{{"lead white", 1.6}, {"raw umber", 2.2}, {"bone black", 0.9}, {"burnt sienna", 0.4}, {"yellow ochre", 0.4}, name="boards, toward me"}
FWARM = pile{{"lead white", 3.0}, {"raw umber", 1.6}, {"yellow ochre", 1.2}, {"burnt sienna", 0.6}, {"bone black", 0.3}, name="boards, in the light off the sun"}
shadem = G("studio/floor", "studio/shadow*")
-- how near a floor point is to a patch of sun: the shade is warmer and a little lighter beside one
function near_sun(x, y) local X, Y = SFLOOR(x, y)
  local u = Y + 0.533 * X
  local best = 9
  for _, w in ipairs{{7.46, 8.66}, {9.86, 11.06}, {12.26, 13.46}} do
    local d = (u < w[1]) and (w[1] - u) or ((u > w[2]) and (u - w[2]) or 0); if d < best then best = d end end
  return clamp(1 - best / 0.5, 0, 1) * clamp((X - 8.6) / 0.8, 0, 1) end
function studio_boards()
  local function near(x, y) local X, Y = SFLOOR(x, y); return clamp((2.2 - Y) / 2.2, 0, 1) end
  work(shadem, {hand="body", tool={kind="filbert", width=11, lay=2.2}, pile=FA,
    piles={{FA, function(x, y) return (1 - 0.8 * near(x, y)) * (1 - 0.6 * near_sun(x, y)) end}, {FB, function(x, y) return 0.8 * (1 - 0.8 * near(x, y)) * (1 - 0.6 * near_sun(x, y)) end},
           {FC, function(x, y) return 0.7 * (1 - 0.8 * near(x, y)) * (1 - 0.6 * near_sun(x, y)) end}, {FNEAR, function(x, y) return 0.004 + 2.2 * near(x, y) end},
           {FWARM, function(x, y) return 0.004 + 1.4 * near_sun(x, y) end}},
    coverage=2.8, clip=true, angle=BOARD, angle_jitter=0.03, length={30, 85}, mix_jitter=0.18, fill=true})
end
studio_boards()
