NW_A = pile{{"lead white", 7}, {"raw umber", 0.9}, {"yellow ochre", 0.45}, {"bone black", 0.15}, name="north wall by the window, warm"}
NW_B = pile{{"lead white", 7}, {"raw umber", 0.7}, {"viridian", 0.14}, {"bone black", 0.18}, {"yellow ochre", 0.2}, name="north wall by the window, in the reef's light"}
NW_C = pile{{"lead white", 4}, {"raw umber", 1.2}, {"yellow ochre", 0.5}, {"bone black", 0.45}, name="north wall, toward me"}
northm = G("seat/north", "seat/north:above")
function near_me(x, y) local V, Z = SIDE(x, y, 4); return clamp(1 - V / 4.86, 0, 1) ^ 0.7 end
function north_wall2()
  lay(northm, NW_C, {w=12, angle=math.pi / 2, jitter=0.25, length={20, 56}, mj=0.3,
    piles={{NW_A, function(x, y) return 0.9 * (1.03 - near_me(x, y)) end}, {NW_B, function(x, y) return 1.03 - near_me(x, y) end}, {NW_C, function(x, y) return 0.03 + 0.8 * near_me(x, y) end}, {FW_B, function(x, y) return 0.5 * near_me(x, y) ^ 2 end}}})
end
dry_all({GAT["seat/north"], {950, 300}, {800, 200}})
north_wall2()
