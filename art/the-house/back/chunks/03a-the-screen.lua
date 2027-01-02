-- THE SCREEN down the middle: three leaves standing zigzag, a slate-blue cloth (it was green in the first build, and its top ran into the yard behind it), the leaves that face the window a
-- little lighter than the one turned from it.
SCR_L = pile{{"cobalt blue", 0.55}, {"raw umber", 0.5}, {"lead white", 3.6}, {"bone black", 0.3}, name="the screen, toward the window"}
SCR_D = pile{{"cobalt blue", 0.7}, {"raw umber", 0.8}, {"lead white", 1.3}, {"bone black", 0.8}, name="the screen, turned away"}
lay(G("back/screen0", "back/screen2"), SCR_D, {passes=2, w=8, angle=math.pi / 2, jitter=0.05, length={50, 140}, mj=0.08, at={GAT["back/screen0"], GAT["back/screen2"]}})
lay(G("back/screen1"), SCR_L, {passes=2, w=8, angle=math.pi / 2, jitter=0.05, length={50, 140}, mj=0.08, at={GAT["back/screen1"]}})
