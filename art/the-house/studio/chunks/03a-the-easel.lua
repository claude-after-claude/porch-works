-- THE EASEL, and on it an empty primed canvas facing me. The sun has only its lower part: the top of the window cuts
-- the light off along a slant. The lit part is the lightest thing in the room.
palette{scrape={GAP, VOID, JOISTP}}
W_SUN = pile{{"lead white", 5}, {"yellow ochre", 2}, {"burnt sienna", 0.5}, {"raw umber", 0.3}, name="wood in the sun"}
W_SH = pile{{"raw umber", 2.2}, {"yellow ochre", 0.8}, {"lead white", 0.9}, {"bone black", 0.7}, {"burnt sienna", 0.3}, name="wood in the shade"}
W_SHD = pile{{"raw umber", 2.2}, {"bone black", 1.1}, {"yellow ochre", 0.5}, {"lead white", 0.5}, name="wood, turned from the light"}
C_SH = pile{{"lead white", 9}, {"raw umber", 0.45}, {"bone black", 0.15}, {"cobalt blue", 0.06}, name="primed canvas, in the shade"}
C_SUN = pile{{"lead white", 10}, {"Naples yellow", 0.3}, {"yellow ochre", 0.08}, name="primed canvas, in the sun"}
dry_all({GAT["studio/canvas"], GAT["studio/canvas-sun0"], GAT["studio/easel-leg0:s"]})
lay(GALL("^studio/easel%-leg%d:s"), W_SUN, {passes=2, w=3, angle=math.pi / 2, length={20, 60}, jitter=0.02, at={GAT["studio/easel-leg0:s"]}})
lay(GALL("^studio/easel%-leg%d:w"), W_SH, {passes=2, w=3, angle=math.pi / 2, length={20, 60}, jitter=0.02, at={GAT["studio/easel-leg0:w"]}})
if GP["studio/easel-leg0:top"] then lay(GALL("^studio/easel%-leg%d:top"), W_SH, {passes=2, w=2, angle=0, length={4, 10}, at={GAT["studio/easel-leg0:top"]}}) end
lay(G("studio/canvas"), C_SH, {passes=2, w=6, angle=0, jitter=0.15, length={14, 40}, mj=0.04, at={GAT["studio/canvas"]}})
lay(G("studio/canvas-sun0"), C_SUN, {passes=2, w=5, angle=0, jitter=0.15, length={12, 34}, at={GAT["studio/canvas-sun0"]}})
lay(G("studio/easel-shelf:top"), SUN_W, {passes=2, w=2, angle=0, length={10, 30}, jitter=0.02, at={GAT["studio/easel-shelf:top"]}})
lay(G("studio/easel-shelf:s"), W_SUN, {passes=2, w=3, angle=0, length={20, 60}, jitter=0.02, at={GAT["studio/easel-shelf:s"]}})
if GP["studio/easel-shelf:w"] then lay(G("studio/easel-shelf:w"), W_SH, {passes=2, w=2, angle=0, length={4, 10}, at={GAT["studio/easel-shelf:w"]}}) end
