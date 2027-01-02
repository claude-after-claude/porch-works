-- ROUND THE ROOM: the porch down the left, its boards in the wing's shade (the grey of "Just left"); the walls where
-- they are cut, dark bands on the ground; and along the bottom a strip of the hall I came from.
palette{scrape={FB, FC, TEAL, DAY}}
S1 = pile{{"lead white", 6}, {"bone black", 0.9}, {"cobalt blue", 0.12}, name="shade on the porch boards"}
S2 = pile{{"lead white", 6.5}, {"bone black", 0.75}, {"raw umber", 0.45}, name="shade, warmer"}
GAP = pile{{"bone black", 3}, {"raw umber", 1.2}, {"burnt sienna", 0.2}, name="a cut wall"}
lay(G("porch/floor"), S1, {passes=2, w=11, angle=0, jitter=0.03, piles={{S1, 1}, {S2, 0.8}}, mj=0.2, length={70, 190}, at={GAT["porch/floor"]}})
lay(G("seat/cut*"), GAP, {passes=2, w=5, angle=BOARD, at={GAT["seat/cut-s"], GAT["seat/cut-a"]}})
lay(G("seat/hall-strip"), FA, {passes=2, w=8, angle=0, length={40, 120}, mj=0.2, piles={{FA, 1}, {TEAL_L, function(x, y) local X, Y = FLOOR(x, y); return 0.9 * gauss((Y - 1.95) / 0.6) end}}, at={GAT["seat/hall-strip"]}})
