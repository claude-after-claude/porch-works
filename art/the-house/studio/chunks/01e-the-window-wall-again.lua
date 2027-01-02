dry_all({GAT["studio/east"], GAT["studio/east:above"], GAT["studio/east:below"]})
window_wall()
eastm = nil
-- each window's sill and the one side of its opening that I see: the sun comes in over them
lay(G("studio/east:sill*"), SUN_W, {passes=2, w=3, angle=BOARD, length={10, 30}, jitter=0.03, at={GAT["studio/east:sill0"], GAT["studio/east:sill1"]}})
lay(G("studio/east:reveal*"), SUN_W, {passes=2, w=3, angle=math.pi / 2, length={20, 60}, jitter=0.03, piles={{SUN_W, 1}, {EW_L, 0.5}}, mj=0.08, at={GAT["studio/east:reveal0b"], GAT["studio/east:reveal1b"]}})
