-- OUTSIDE, seen through the east windows and the far door: the land in the sun, and the landing in the house's shade.
OUT_SUN = pile{{"lead white", 10}, {"chrome yellow", 0.2}, {"viridian", 0.3}, {"yellow ochre", 0.45}, name="the land in the sun"}
OUT_SUN2 = pile{{"lead white", 9}, {"chrome yellow", 0.2}, {"viridian", 0.45}, {"yellow ochre", 0.6}, name="the land in the sun, deeper"}
OUT_BOARDS = pile{{"lead white", 4.4}, {"raw umber", 1.3}, {"yellow ochre", 0.5}, {"burnt sienna", 0.25}, {"bone black", 0.15}, name="the landing, in the house's shade"}
lay(G("landing/east-below", "landing/yard-below"), OUT_SUN, {passes=2, w=5, angle=0.3, jitter=0.5, length={10, 30}, mj=0.1, piles={{OUT_SUN, 1}, {OUT_SUN2, 0.7}}, at={GAT["landing/east-below"], GAT["landing/yard-below"]}})
lay(G("landing/boards"), OUT_BOARDS, {passes=2, w=4, angle=0, length={10, 30}, at={GAT["landing/boards"]}})
