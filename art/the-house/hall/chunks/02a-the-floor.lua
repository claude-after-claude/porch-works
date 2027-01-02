-- THE FLOOR: boards running away from me, strokes of three colours at one value, as on the porch. Four lights lie on
-- it: the lamp's by the door, warm; a cool one out of each room to the west; and the daylight in at the back door.
-- A light on boards is the same boards, lighter: every stroke dips by where it lands, so the lights have no edge.
palette{scrape={WALL_M, WALL_D, WALL_LAMP, ROOM_F, ROOM_W, REVEAL}}
FA = pile{{"lead white", 2.2}, {"raw umber", 2}, {"yellow ochre", 0.9}, {"burnt sienna", 0.5}, {"bone black", 0.55}, name="boards"}
FB = pile{{"lead white", 2.2}, {"raw umber", 1.6}, {"burnt sienna", 1}, {"yellow ochre", 0.6}, {"bone black", 0.55}, name="boards, pinker"}
FC = pile{{"lead white", 2.6}, {"raw umber", 1.8}, {"bone black", 0.6}, {"yellow ochre", 0.4}, name="boards, greyer"}
FFAR = pile{{"lead white", 1.6}, {"raw umber", 2.2}, {"bone black", 0.9}, {"burnt sienna", 0.4}, {"yellow ochre", 0.4}, name="boards, where no light reaches"}
LA = pile{{"lead white", 5}, {"yellow ochre", 2}, {"burnt sienna", 0.5}, {"raw umber", 0.3}, name="lamplight on the boards"}
LB = pile{{"lead white", 4}, {"yellow ochre", 1.6}, {"burnt sienna", 1.0}, {"raw umber", 0.5}, name="lamplight, pinker"}
CA = pile{{"lead white", 4.4}, {"raw umber", 1.3}, {"yellow ochre", 0.5}, {"burnt sienna", 0.25}, {"bone black", 0.15}, name="daylight on the boards"}
CB = pile{{"lead white", 5.2}, {"raw umber", 1.2}, {"bone black", 0.25}, {"yellow ochre", 0.3}, name="daylight, cooler"}
BOARD = math.atan(-124, 52)
function w_lamp(x, y) local X, Y = FLOOR(x, y); return gauss(math.sqrt(((X - 5.85) / 0.9) ^ 2 + ((Y - 0.7) / 0.95) ^ 2)) end
local function from_west(X, Y, yc, far) local t = X - 5; return clamp(1 - t / far, 0, 1) * gauss((Y - yc) / (0.42 + 0.3 * t)) end
function w_cool(x, y) local X, Y = FLOOR(x, y)
  local t = 8 - Y
  local yard = clamp(1 - t / 2.6, 0, 1) * gauss((X - 5.75 - 0.12 * t) / (0.45 + 0.25 * t))
  return math.min(1, 0.85 * from_west(X, Y, 2.09, 2.1) + 0.7 * from_west(X, Y, 6.09, 1.9) + yard) end
function w_far(x, y) local X, Y = FLOOR(x, y); return clamp(math.min(Y - 2.8, 6.0 - Y) / 1.2, 0, 1) end
floorm = G("hall/floor")
function hall_boards()
  local function dim(x, y) return math.max(0.004, 1 - math.min(1, 1.5 * w_lamp(x, y) + 1.3 * w_cool(x, y))) end
  work(floorm, {hand="body", tool={kind="filbert", width=11, lay=2.2}, pile=FA,
    piles={{FA, function(x, y) return dim(x, y) * (1 - 0.8 * w_far(x, y)) end}, {FB, function(x, y) return 0.8 * dim(x, y) * (1 - 0.8 * w_far(x, y)) end},
           {FC, function(x, y) return 0.7 * dim(x, y) * (1 - 0.8 * w_far(x, y)) end}, {FFAR, function(x, y) return 2.2 * dim(x, y) * w_far(x, y) end},
           {LA, function(x, y) return 2.0 * w_lamp(x, y) end}, {LB, function(x, y) return 1.2 * w_lamp(x, y) end},
           {CA, function(x, y) return 1.6 * w_cool(x, y) end}, {CB, function(x, y) return 1.2 * w_cool(x, y) end}},
    coverage=2.8, clip=true, angle=BOARD, angle_jitter=0.03, length={30, 85}, mix_jitter=0.22, fill=true})
end
hall_boards()
