-- THE FLOOR: boards, three colours at one value; the window's light on them, which is the yard's and has no sun in
-- it; and under each table the floor is darker, which is what stands a table on a floor.
palette{scrape={FW_A, FW_B, FW_C, NW_A, NW_B, NW_C, REVEAL, SILLW, CORK}}
FA = pile{{"lead white", 2.5}, {"raw umber", 2}, {"yellow ochre", 0.9}, {"burnt sienna", 0.5}, {"bone black", 0.5}, name="boards"}
FB = pile{{"lead white", 2.5}, {"raw umber", 1.6}, {"burnt sienna", 1}, {"yellow ochre", 0.6}, {"bone black", 0.5}, name="boards, pinker"}
FC = pile{{"lead white", 2.9}, {"raw umber", 1.8}, {"bone black", 0.55}, {"yellow ochre", 0.4}, name="boards, greyer"}
FDARK = pile{{"lead white", 1.6}, {"raw umber", 2.2}, {"bone black", 0.9}, {"burnt sienna", 0.4}, {"yellow ochre", 0.4}, name="boards, under a table"}
DAY_A = pile{{"lead white", 5.2}, {"raw umber", 1.2}, {"yellow ochre", 0.5}, {"burnt sienna", 0.2}, {"bone black", 0.1}, name="daylight on the boards"}
DAY_B = pile{{"lead white", 7.5}, {"raw umber", 0.9}, {"bone black", 0.14}, {"yellow ochre", 0.3}, {"viridian", 0.08}, name="daylight, nearest the window"}
function w_day(x, y) local X, Y = FLOOR(x, y)
  local t = 8 - Y
  local half = 1.0 + 0.4 * t
  local side = clamp((half - math.abs(X - 2.4)) / 0.35, 0, 1)
  return side * clamp((3.3 - t) / 1.0, 0, 1) end
local function under(X, Y, x0, y0, x1, y1) local dx = math.max(x0 - X, 0, X - x1); local dy = math.max(y0 - Y, 0, Y - y1); return clamp(1 - math.sqrt(dx * dx + dy * dy) / 0.22, 0, 1) end
function w_under(x, y) local X, Y = FLOOR(x, y)
  return math.max(under(X, Y, 0.75, 5.6, 1.95, 6.5), under(X, Y, 2.85, 5.6, 4.05, 6.5), under(X, Y, 1.2, 4.75, 1.62, 5.17), under(X, Y, 3.5, 4.6, 3.92, 5.02)) end
floorm = G("back/floor")
function boards()
  local function plain(x, y) return math.max(0.004, (1 - w_day(x, y)) * (1 - w_under(x, y))) end
  work(floorm, {hand="body", tool={kind="filbert", width=11, lay=2.2}, pile=FA,
    piles={{FA, plain}, {FB, function(x, y) return 0.8 * plain(x, y) end}, {FC, function(x, y) return 0.7 * plain(x, y) end},
           {FDARK, function(x, y) return 3.0 * w_under(x, y) end},
           {DAY_A, function(x, y) local X, Y = FLOOR(x, y); return 2.4 * w_day(x, y) * (1 - w_under(x, y)) * clamp((8 - Y) / 2.2, 0.25, 1) end},
           {DAY_B, function(x, y) local X, Y = FLOOR(x, y); return 2.6 * w_day(x, y) * (1 - w_under(x, y)) * clamp(1 - (8 - Y) / 2.2, 0, 1) end}},
    coverage=2.8, clip=true, angle=BOARD, angle_jitter=0.03, length={24, 64}, mix_jitter=0.16, fill=true})
end
boards()
