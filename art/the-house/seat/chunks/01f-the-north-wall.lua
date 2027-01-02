-- THE NORTH WALL, on the right, running toward the window: it takes the reef's light at its far end and loses it
-- coming toward me. In it a doorway through to the back room, which has its own window.
NW_A = pile{{"lead white", 7}, {"raw umber", 0.9}, {"yellow ochre", 0.45}, {"bone black", 0.26}, name="north wall by the window, warm"}
NW_B = pile{{"lead white", 7}, {"raw umber", 0.7}, {"viridian", 0.14}, {"bone black", 0.18}, {"yellow ochre", 0.2}, name="north wall by the window, in the reef's light"}
NW_C = pile{{"lead white", 4}, {"raw umber", 1.2}, {"yellow ochre", 0.5}, {"bone black", 0.45}, name="north wall, toward me"}
ROOM_F = pile{{"lead white", 5}, {"raw umber", 1.0}, {"bone black", 0.35}, {"yellow ochre", 0.3}, {"cobalt blue", 0.05}, name="the back room's floor"}
northm = G("seat/north", "seat/north:above")
function near_me(x, y) local V, Z = SIDE(x, y, 4); return clamp(1 - V / 4.86, 0, 1) ^ 0.7 end
function north_wall()
  lay(northm, NW_C, {w=12, angle=math.pi / 2, jitter=0.2, length={20, 56}, mj=0.1,
    piles={{NW_A, function(x, y) return 0.8 * (1.03 - near_me(x, y)) end}, {NW_B, function(x, y) return 1.03 - near_me(x, y) end}, {NW_C, function(x, y) return 0.03 + 1.1 * near_me(x, y) end}}})
end
north_wall()
lay(G("back/floor"), ROOM_F, {passes=2, w=5, angle=0, at={GAT["back/floor"]}})
if GP["back/west"] then lay(G("back/west"), FW_A, {passes=2, w=5, angle=math.pi / 2, at={GAT["back/west"]}}) end
