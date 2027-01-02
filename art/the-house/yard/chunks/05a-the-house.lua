-- THE HOUSE, behind us and cut away: its back wall as a dark band on the ground with the doorway's gap, and a strip
-- of each room: the back room's boards, the hall's, and the wing's joists over the dark.
palette{scrape={TREAD_SH, TREAD_SUN, RISER_SH, RISER_SUN, DOOR_A, DOOR_B, DOOR_J}}
GAP = pile{{"bone black", 3}, {"raw umber", 1.2}, {"burnt sienna", 0.2}, name="a cut wall"}
VOID = pile{{"bone black", 3}, {"raw umber", 1.6}, {"lead white", 0.35}, {"cobalt blue", 0.15}, name="the dark under the wing"}
JOISTP = pile{{"raw umber", 2}, {"yellow ochre", 1}, {"lead white", 1.1}, {"bone black", 0.5}, {"burnt sienna", 0.3}, name="a joist"}
IN_A = pile{{"lead white", 1.6}, {"raw umber", 2.2}, {"bone black", 0.9}, {"burnt sienna", 0.4}, {"yellow ochre", 0.4}, name="boards indoors"}
IN_B = pile{{"lead white", 1.6}, {"raw umber", 1.8}, {"burnt sienna", 0.9}, {"bone black", 0.8}, {"yellow ochre", 0.4}, name="boards indoors, pinker"}
SILL = pile{{"lead white", 2.6}, {"raw umber", 1.6}, {"yellow ochre", 0.9}, {"burnt sienna", 0.4}, {"bone black", 0.3}, name="the sill"}
local BOARD = math.atan(-66, 14)
local at = {GAT["ydhouse/floor-back"], GAT["ydhouse/floor-hall"], GAT["ydhouse/cut-a"]}
lay(G("ydhouse/floor-back", "ydhouse/floor-hall"), IN_A, {passes=2, w=8, angle=BOARD, jitter=0.03, length={20, 50}, mj=0.1, piles={{IN_A, 1}, {IN_B, 0.8}}, at=at})
lay(G("ydhouse/floor-wing"), VOID, {passes=2, w=8, angle=0, jitter=0.05, length={30, 90}, at=at})
lay(GALL("^ydhouse/cut"), GAP, {passes=2, w=4, angle=0, jitter=0.03, length={30, 90}, at=at})
lay(GALL("^ydhouse/joist"), JOISTP, {passes=2, w=3, angle=0, jitter=0.02, length={40, 120}, at=at})
lay(G("ydhouse/sill"), SILL, {passes=2, w=3, angle=0, jitter=0.03, length={20, 60}, at=at})
