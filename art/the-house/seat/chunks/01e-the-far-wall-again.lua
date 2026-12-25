dry_all({GAT["seat/west"], {120, 120}, {700, 150}, {400, 330}})
far_wall()
farm = nil
lay(G("seat/west:reveal0b"), REVEAL, {passes=2, w=3, angle=math.pi / 2, length={40, 120}, jitter=0.02, at={GAT["seat/west:reveal0b"]}})
SILLW = pile{{"lead white", 3}, {"raw umber", 1.4}, {"yellow ochre", 1}, {"burnt sienna", 0.3}, {"bone black", 0.2}, name="the sill"}
lay(G("seat/west:sill0"), SILLW, {passes=2, w=3, angle=0, length={40, 120}, jitter=0.02, at={GAT["seat/west:sill0"]}})
