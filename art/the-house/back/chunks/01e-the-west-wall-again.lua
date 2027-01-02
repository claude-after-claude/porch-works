dry_all({GAT["back/west"], {40, 200}, {100, 500}})
west_wall()
westm = nil
CORK = pile{{"yellow ochre", 2}, {"raw umber", 1.2}, {"burnt sienna", 0.5}, {"lead white", 1.4}, name="the pinboard"}
lay(G("back/pinboard"), CORK, {passes=2, w=6, angle=math.pi / 2, jitter=0.3, length={14, 40}, mj=0.12, at={GAT["back/pinboard"]}})
