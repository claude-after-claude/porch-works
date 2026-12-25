-- AT THE EASEL'S FOOT, in the sun: a jar, and across it a brush that is still wet. Its tip is the red that goes
-- through the house: the cloth on the porch chair, the cushion on the window seat, the lamp's stem in the back room.
palette{scrape=DABS}
JAR_L = pile{{"lead white", 6}, {"cobalt blue", 0.5}, {"viridian", 0.2}, {"bone black", 0.12}, name="the jar, toward the sun"}
JAR_D = pile{{"lead white", 2.2}, {"cobalt blue", 0.7}, {"bone black", 0.5}, {"raw umber", 0.3}, name="the jar, its shaded side"}
HANDLE = pile{{"bone black", 2}, {"raw umber", 1.5}, {"lead white", 0.2}, name="a brush's handle"}
RED = pile{{"vermilion", 2}, {"yellow ochre", 0.6}, {"lead white", 0.3}, name="the red"}
dry_all({GAT["studio/jar:s"], GAT["studio/brush"]})
lay(G("studio/jar:s"), JAR_L, {passes=2, w=2, angle=math.pi / 2, length={6, 16}, at={GAT["studio/jar:s"]}})
lay(G("studio/jar:w"), JAR_D, {passes=2, w=2, angle=math.pi / 2, length={6, 16}, at={GAT["studio/jar:w"]}})
lay(G("studio/jar:top"), SUN_W, {passes=2, w=2, angle=0, length={4, 10}, at={GAT["studio/jar:top"]}})
lay(G("studio/brush"), HANDLE, {passes=2, w=2, angle=0.3, length={8, 24}, at={GAT["studio/brush"]}})
lay(G("studio/brush-tip"), RED, {passes=2, w=2, angle=0.3, length={3, 8}, at={GAT["studio/brush-tip"]}})
