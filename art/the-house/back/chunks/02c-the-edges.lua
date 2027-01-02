-- ROUND THE ROOM: the walls where they are cut, dark bands on the ground, with a gap where each door is; along the
-- bottom a strip of the window seat room's floor; on the right the hall's.
palette{scrape={FB, FC, DAY_B}}
GAP = pile{{"bone black", 3}, {"raw umber", 1.2}, {"burnt sienna", 0.2}, name="a cut wall"}
lay(G("back/cut*"), GAP, {passes=2, w=5, angle=0, at={GAT["back/cut-s-a"], GAT["back/cut-e-a"]}})
-- each doorway's threshold, in the floor of the room it leads to (bare ground in the first build, and too bright)
lay(G("back/door-e"), FDARK, {passes=2, w=4, angle=BOARD, length={10, 30}, mj=0.15, piles={{FDARK, 1}, {FA, 1}}, at={GAT["back/door-e"]}})
lay(G("back/door-s"), FA, {passes=2, w=4, angle=0, length={10, 30}, mj=0.15, piles={{FA, 1}, {DAY_A, 0.5}}, at={GAT["back/door-s"]}})
lay(G("back/seat-strip"), FA, {passes=2, w=8, angle=math.atan(-78, -40), length={30, 80}, mj=0.2, piles={{FA, 1}, {DAY_A, 0.4}}, at={GAT["back/seat-strip"]}})
lay(G("back/hall-strip"), FDARK, {passes=2, w=8, angle=BOARD, length={40, 120}, mj=0.2, piles={{FDARK, 1}, {FA, 0.7}, {DAY_A, function(x, y) local X, Y = FLOOR(x, y); return 0.9 * gauss((Y - 5.95) / 0.6) * clamp(1 - (X - 5) / 1.6, 0, 1) end}}, at={GAT["back/hall-strip"]}})
