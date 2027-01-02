-- I laid the wall behind the piano and then the piano into it wet, so the piano is mauve and streaky, and ochre with
-- black made the floor olive. Five days. The piano again over dry paint, and a warm brown glaze down the boards.
wait(5 * 24 * 60)
work(rect(PL, 0, PR - PL, GAP), {hand="broad", angle=1.54, angle_jitter=0.05, coverage=3, fill=true, length={120, 260}, edge="firm",
     piles={{walnut, function(x, y) return clamp(1 - (x - PL) / 700, 0.2, 1) end}, {ebony, function(x, y) return clamp((x - PL) / 600, 0.25, 1) + clamp((170 - y) / 120, 0, 1.2) end}}})
work(rect(PL + 4, GAP - 2, PR - PL - 8, FY - GAP + 3), {hand="body", pile=ebony, angle=0, angle_jitter=0.1, coverage=2.6, fill=true, length={30, 80}, edge="soft"})
warm = pile{{"burnt sienna", 2}, {"raw sienna", 1}, {"Mars brown", 0.6}, medium=0.6, name="warm"}
shade = pile{{"raw umber", 2}, {"bone black", 0.8}, {"burnt sienna", 0.8}, medium=0.5, name="shade"}
floor_m = rect(0, FY + 2, W, H - FY) + rect(0, FY - 24, PL - 4, 30) + rect(PR + 4, FY - 24, W - PR, 30)
work(floor_m, {hand="glaze", angle=function(x, y) return math.atan(y - HY + 30, x - 500) end, angle_jitter=0.05, coverage=1.3, length={100, 260},
     piles={{warm, function(x, y) return 1 end}, {shade, function(x, y) return 1.6 * clamp((y - 575) / 130, 0, 1) end}}})
