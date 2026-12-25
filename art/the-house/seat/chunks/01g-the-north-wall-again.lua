dry_all({GAT["seat/north"], {950, 300}, {800, 200}})
north_wall()
northm = nil
lay(G("seat/north:reveal0a"), REVEAL, {passes=2, w=3, angle=math.pi / 2, length={40, 120}, jitter=0.02, at={GAT["seat/north:reveal0a"]}})
lay(G("seat/north:sill0"), ROOM_F, {passes=2, w=3, angle=0, at={GAT["seat/north:sill0"]}})
