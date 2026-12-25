-- THE FLOOR: boards running to the window, three colours at one value, and on them the light from the reef, which is
-- a little green and has no edge.
palette{scrape={FW_A, FW_B, FW_C, FW_D, FRAME, NW_A, NW_B, NW_C, SILLW, SAND, TIP}}
FA = pile{{"lead white", 2.5}, {"raw umber", 2}, {"yellow ochre", 0.9}, {"burnt sienna", 0.5}, {"bone black", 0.5}, name="boards"}
FB = pile{{"lead white", 2.5}, {"raw umber", 1.6}, {"burnt sienna", 1}, {"yellow ochre", 0.6}, {"bone black", 0.5}, name="boards, pinker"}
FC = pile{{"lead white", 2.9}, {"raw umber", 1.8}, {"bone black", 0.55}, {"yellow ochre", 0.4}, name="boards, greyer"}
TEAL = pile{{"lead white", 5.5}, {"raw umber", 1.0}, {"viridian", 0.3}, {"cobalt blue", 0.12}, {"yellow ochre", 0.3}, name="reef light on the boards"}
TEAL_L = pile{{"lead white", 8}, {"raw umber", 0.6}, {"viridian", 0.3}, {"cobalt blue", 0.1}, {"yellow ochre", 0.25}, name="reef light, nearest the window"}
-- the light is the window's shape thrown down the floor, widening as it comes, with an edge that wavers a little
-- because it has come through water; and in it the window's own cross, the shadow of the upright and of the bar
-- (neon, 12 Dec: without it the light "reads slightly like a brushy rug")
function w_reef(x, y) local X, Y = FLOOR(x, y)
  local t = X - 0.55                                   -- metres out from the bench
  if t < 0 then return 0 end
  local half = 1.4 + 0.42 * t + 0.07 * math.sin(3.1 * X + 1.3)
  local side = clamp((half - math.abs(Y - 2.0 + 0.05 * math.sin(2.3 * X))) / 0.2, 0, 1)
  local reach = clamp((3.5 + 0.12 * math.sin(4 * Y) - t) / 0.9, 0, 1)
  local upright = gauss((Y - 2.0 + 0.03 * math.sin(2.3 * X)) / (0.07 + 0.025 * t))
  local bar = gauss((t - 2.75 - 0.05 * math.sin(3 * Y)) / 0.1)
  return side * reach * (1 - 0.8 * math.max(upright, bar)) end
function near_window(x, y) local X, Y = FLOOR(x, y); return clamp(1 - (X - 0.55) / 2.6, 0, 1) end
-- and at the doorway on the right, the back room's daylight coming a little way in
function w_door(x, y) local X, Y = FLOOR(x, y)
  local t = 4 - Y
  return clamp(1 - t / 1.5, 0, 1) * gauss((X - 2.05 + 0.1 * t) / (0.4 + 0.3 * t)) end
DAY = pile{{"lead white", 4.6}, {"raw umber", 1.2}, {"yellow ochre", 0.5}, {"burnt sienna", 0.2}, {"bone black", 0.15}, name="the back room's daylight on the boards"}
floorm = G("seat/floor")
function boards()
  local function dim(x, y) return math.max(0.004, (1 - w_reef(x, y)) * (1 - 0.9 * w_door(x, y))) end
  work(floorm, {hand="body", tool={kind="filbert", width=11, lay=2.2}, pile=FA,
    piles={{FA, dim}, {FB, function(x, y) return 0.8 * dim(x, y) end}, {FC, function(x, y) return 0.7 * dim(x, y) end},
           {TEAL, function(x, y) return 2.0 * w_reef(x, y) * (1 - 0.7 * near_window(x, y)) end}, {TEAL_L, function(x, y) return 2.2 * w_reef(x, y) * near_window(x, y) end},
           {DAY, function(x, y) return 2.0 * w_door(x, y) * (1 - w_reef(x, y)) end}},
    coverage=2.8, clip=true, angle=BOARD, angle_jitter=0.03, length={20, 52}, mix_jitter=0.16, fill=true})
end
boards()
