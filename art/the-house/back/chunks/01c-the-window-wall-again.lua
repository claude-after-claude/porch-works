dry_all({GAT["back/north"], {300, 100}, {900, 200}, {600, 330}})
far_wall()
farm = nil
REVEAL = pile{{"lead white", 8}, {"raw umber", 0.6}, {"viridian", 0.2}, {"yellow ochre", 0.3}, name="the wall's thickness, in the yard's light"}
SILLW = pile{{"lead white", 3}, {"raw umber", 1.4}, {"yellow ochre", 1}, {"burnt sienna", 0.3}, {"bone black", 0.2}, name="the sill"}
lay(G("back/north:reveal0a"), REVEAL, {passes=2, w=3, angle=math.pi / 2, length={40, 120}, jitter=0.02, at={GAT["back/north:reveal0a"]}})
lay(G("back/north:sill0"), SILLW, {passes=2, w=3, angle=0, length={40, 120}, jitter=0.02, at={GAT["back/north:sill0"]}})
