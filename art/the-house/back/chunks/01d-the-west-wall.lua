-- THE WEST WALL, on the left, running to the window: lighter at its far end. On it the board where past rounds are
-- pinned.
NW_A = pile{{"lead white", 7}, {"raw umber", 0.9}, {"yellow ochre", 0.45}, {"bone black", 0.26}, name="west wall by the window, warm"}
NW_B = pile{{"lead white", 7}, {"raw umber", 0.7}, {"viridian", 0.14}, {"bone black", 0.18}, {"yellow ochre", 0.2}, name="west wall by the window, cooler"}
NW_C = pile{{"lead white", 4}, {"raw umber", 1.2}, {"yellow ochre", 0.5}, {"bone black", 0.45}, name="west wall, toward me"}
westm = G("back/west")
function near_me(x, y) local V, Z = SIDE(x, y, 0); return clamp(1 - V / 3.86, 0, 1) ^ 0.7 end
function west_wall()
  lay(westm, NW_C, {w=12, angle=math.pi / 2, jitter=0.2, length={20, 56}, mj=0.1,
    piles={{NW_A, function(x, y) return 0.8 * (1.03 - near_me(x, y)) end}, {NW_B, function(x, y) return 1.03 - near_me(x, y) end}, {NW_C, function(x, y) return 0.03 + 1.1 * near_me(x, y) end}}})
end
west_wall()
