dry_all({GAT["studio/north"], GAT["studio/north:above"]})
far_wall()
farm = nil
-- the door's own thickness and its threshold, in the daylight from outside; and where the third window's sun, which
-- reaches this wall before it reaches the floor, climbs it beside the door
SUN_A = pile{{"lead white", 8}, {"yellow ochre", 1.3}, {"Naples yellow", 0.8}, {"raw umber", 0.3}, name="the sun on boards"}
SUN_B = pile{{"lead white", 7}, {"yellow ochre", 1.5}, {"burnt sienna", 0.3}, {"Naples yellow", 0.5}, name="the sun on boards, pinker"}
SUN_W = pile{{"lead white", 9}, {"yellow ochre", 0.9}, {"Naples yellow", 0.6}, name="the sun on a wall"}
if GP["studio/north:reveal0b"] then lay(G("studio/north:reveal0b"), OUT_BOARDS, {passes=2, w=3, angle=math.pi / 2, length={30, 90}, jitter=0.02, at={GAT["studio/north:reveal0b"]}}) end
if GP["studio/north:sill0"] then lay(G("studio/north:sill0"), NW_L, {passes=2, w=3, angle=0, length={10, 30}, at={GAT["studio/north:sill0"]}}) end
dry_all({GAT["studio/sun-on-wall"]})
lay(G("studio/sun-on-wall"), SUN_W, {passes=2, w=3, angle=math.pi / 2, length={8, 24}, jitter=0.05, at={GAT["studio/sun-on-wall"]}})
