-- THE TABLE: the second large light, warm, pale far off where the day lies on it and a step or two down toward me.
-- Painted everywhere except the hand. Under the window the polished top gives the window back, faintly.
TABLE_F = pile{{"lead white", 8}, {"raw umber", 0.7}, {"yellow ochre", 0.35}, {"bone black", 0.05}, name="table, far"}      -- 201,178,159
TABLE_N = pile{{"lead white", 5}, {"raw umber", 1.2}, {"yellow ochre", 0.4}, {"bone black", 0.25}, name="table, near"}      -- 161,140,128
TABLE_S = pile{{"lead white", 10}, {"raw umber", 0.35}, {"yellow ochre", 0.2}, name="table, the window in it"}              -- about 220,203,185
tablem = rect(0, FAR, 1000, 1250 - FAR) * NH
function near(x, y) return clamp((y - FAR) / (1250 - FAR), 0, 1) ^ 0.8 end
sx0, sx1 = X(WL, TABLE_D), X(WR, TABLE_D)
function sheen(x, y)
  local t = (y - FAR) / 330; if t > 1 then return 0 end
  local a, b = sx0 - 60 * t, sx1 + 40 * t
  return 0.95 * (1 - t) ^ 1.3 * clamp((x - a) / 40, 0, 1) * clamp((b - x) / 40, 0, 1)
end
function lay_table()
  work(tablem, {hand="body", tool="filbert 18", pile=TABLE_F,
                piles={{TABLE_F, function(x, y) return 1.1 - near(x, y) end}, {TABLE_N, function(x, y) return 0.1 + near(x, y) end}, {TABLE_S, sheen}},
                coverage=2.6, clip=true, angle=0, angle_jitter=0.03, length={160, 340}, mix_jitter=0.03, fill=true})
  blend(tablem, {angle=0})
end
lay_table()
