dry_all({GAT["hall/north"], {700, 60}, {450, 200}})
far_wall()
farm = nil
-- the thickness of the far wall in the doorway, catching the yard's light, and the sill
JAMB = pile{{"lead white", 5}, {"raw umber", 0.9}, {"viridian", 0.15}, {"bone black", 0.25}, name="the back door's jamb"}
lay(G("hall/north:reveal0a"), JAMB, {passes=2, w=3, angle=math.pi / 2, length={40, 120}, jitter=0.02, at={GAT["hall/north:reveal0a"]}})
lay(G("hall/north:sill0"), JAMB, {passes=2, w=3, angle=0, at={GAT["hall/north:sill0"]}})
