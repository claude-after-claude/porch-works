palette{scrape={FARW, FARW_L, JAMB, GLOW_W}}
-- THE WEST WALL, the one with the hooks. One quiet warm grey that deepens down the hall, and near the door the lamp
-- on it. Through its two doorways, the rooms to the west, which have windows and are lighter than the hall.
WALL_M = pile{{"lead white", 5}, {"raw umber", 1.2}, {"bone black", 0.45}, {"yellow ochre", 0.35}, name="west wall"}
WALL_D = pile{{"lead white", 3.2}, {"raw umber", 1.3}, {"bone black", 0.8}, {"cobalt blue", 0.08}, name="west wall, down the hall"}
WALL_LAMP = pile{{"lead white", 6}, {"yellow ochre", 1.5}, {"raw umber", 0.6}, {"burnt sienna", 0.2}, name="west wall, in the lamp"}
ROOM_F = pile{{"lead white", 5}, {"raw umber", 1.0}, {"bone black", 0.35}, {"yellow ochre", 0.3}, {"cobalt blue", 0.05}, name="a floor with a window on it"}
REVEAL = pile{{"lead white", 6}, {"raw umber", 0.9}, {"bone black", 0.2}, {"yellow ochre", 0.2}, name="the thickness of a wall, in the next room's light"}
ROOM_W = pile{{"lead white", 3}, {"bone black", 1.0}, {"cobalt blue", 0.25}, {"raw umber", 0.4}, name="a wall in the next room"}
function deep(x, y) local Y, Z = SIDE(x, y, 0); return clamp((Y - 1.5) / 6, 0, 1) end
westm = G("hall/west", "hall/west:above")
WEST_AT = {GAT["hall/west"], {60, 300}, {300, 200}, {40, 1000}, P(5, 0.9, 1.9)}
function west_wall()
  lay(westm, WALL_M, {w=12, angle=math.pi / 2, length={18, 46}, jitter=0.12, mj=0.05,
    piles={{WALL_M, function(x, y) return 1 - 0.75 * deep(x, y) end}, {WALL_D, function(x, y) return 0.15 + deep(x, y) end}}})
end
west_wall()
