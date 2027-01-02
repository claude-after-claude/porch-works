-- BY THE DOOR, in the house's shadow: the tall grass that the hall sees through the doorway. The same nine clumps
-- (hall/chunks/01b), every blade one stroke. Nobody has stepped past the sill, so it stands right up to it.
G_SH = pile{{"viridian", 1.4}, {"raw umber", 0.7}, {"yellow ochre", 0.7}, {"bone black", 0.6}, {"lead white", 0.8}, name="tall grass in the shade"}
G_SH2 = pile{{"viridian", 1.8}, {"yellow ochre", 0.9}, {"bone black", 0.7}, {"lead white", 0.6}, name="tall grass in the shade, greener"}
local seed = 7
local function hr() seed = (seed * 1103515245 + 12345) % 2147483648; return seed / 2147483648 end
local gb = brush{kind="round", width=4, point=1}
local k = 0
dry_all({GAT["yd/house-shade"]})
for _, pl in ipairs{{4.5, 10.3, 1.5, 7}, {5.05, 10.2, 2.0, 9}, {5.5, 10.25, 1.3, 6}, {4.75, 9.75, 1.7, 8}, {5.3, 9.6, 1.25, 7}, {4.45, 9.35, 1.1, 6}, {5.0, 9.15, 1.5, 7}, {5.75, 9.9, 0.9, 5}, {4.7, 8.9, 0.7, 5}} do
  local gx, gy, gh, n = pl[1], pl[2], pl[3], pl[4]
  n = n * 2
  for i = 1, n do
    local lean = (i - (n + 1) / 2) / n * 0.8 + (hr() - 0.5) * 0.3
    local h = gh * (0.55 + 0.45 * hr())
    local b, t = P(gx + 0.1 * (hr() - 0.5), gy, 0), P(gx + lean, gy, h)
    local wdt = 1.3 + 1.5 * hr()
    gb:reload((k % 2 == 0) and G_SH or G_SH2, 0.9); k = k + 1
    local p = gb:pressure_for(wdt)
    gb:gesture({{b[1], b[2], p * 0.5}, {(b[1] + t[1]) / 2 + (t[1] - b[1]) * 0.08, (b[2] + t[2]) / 2, p}, {t[1], t[2], 0}}, {})
  end
end
