-- THE BASEMENT'S WALLS: the far one, behind the boxes, and the north one on the right. Dark, and lighter where the
-- day from the hatch reaches them: one passage over each wall, its three mixes weighted by the light at every point
-- (stretched, so that the best-lit part of a wall reaches the light mix: unstretched, the whole basement was a fog
-- between two greys).
palette{scrape={EARTH, EARTH_B, YARD, ROOMF, HALL_A, HALL_B, HALL_C, HALL_N, REVEAL, RAIL, HOOK, PAPER_H, REDP, ORANGE}}
WALL_D = pile{{"raw umber", 2}, {"bone black", 2.2}, {"lead white", 0.35}, {"cobalt blue", 0.1}, name="basement wall, in the dark"}
WALL_M = pile{{"lead white", 1.7}, {"raw umber", 1.7}, {"bone black", 0.8}, {"yellow ochre", 0.4}, name="basement wall"}
WALL_L = pile{{"lead white", 4}, {"raw umber", 1.2}, {"yellow ochre", 0.7}, {"bone black", 0.2}, name="basement wall, in the light from the hatch"}
westm, northm = G("cellar/west"), G("cellar/north")
local function tone_west(x, y) local Y, Z = FAR(x, y, 3); return clamp(2.2 * TONE(LIGHT(5, Y, Z, 1, 0, 0)), 0, 1) end
local function tone_north(x, y) local V, Z = SIDE(x, y, 8); return clamp(2.2 * TONE(LIGHT(8 - V, 8, Z, 0, -1, 0)), 0, 1) end
function cellar_walls()
  work(westm, {hand="body", tool={kind="filbert", width=9, lay=2.3}, pile=WALL_M, piles=piles3(WALL_D, WALL_M, WALL_L, tone_west),
    coverage=2.8, clip=true, angle=0.3, angle_jitter=0.6, length={9, 24}, mix_jitter=0.03, fill=true})
  work(northm, {hand="body", tool={kind="filbert", width=9, lay=2.3}, pile=WALL_D, piles=piles3(WALL_D, WALL_M, WALL_L, tone_north),
    coverage=2.8, clip=true, angle=0.3, angle_jitter=0.6, length={9, 24}, mix_jitter=0.03, fill=true})
end
cellar_walls()
