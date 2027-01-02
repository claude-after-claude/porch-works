-- THE SEAT under the window: a bench, against the light, and on it the red cushion, the one red in the room.
-- Somebody has just got up: the cushion still holds the place.
palette{scrape={S1, S2, FA}}
BENCH_T = pile{{"lead white", 3}, {"raw umber", 1.4}, {"yellow ochre", 1}, {"burnt sienna", 0.3}, {"bone black", 0.2}, name="bench, its top"}
BENCH_F = pile{{"raw umber", 2.2}, {"burnt sienna", 0.6}, {"yellow ochre", 0.6}, {"bone black", 0.7}, {"lead white", 0.5}, name="bench, the face toward me"}
RED_L = pile{{"vermilion", 2}, {"yellow ochre", 0.6}, {"lead white", 0.3}, name="the red"}
RED_D = pile{{"vermilion", 1}, {"burnt sienna", 1}, {"raw umber", 0.6}, {"cobalt blue", 0.2}, name="the red, turned from the light"}
lay(G("seat/bench:top"), BENCH_T, {passes=2, w=4, angle=0, length={20, 60}, at={GAT["seat/bench:top"]}})
lay(G("seat/bench:e"), BENCH_F, {passes=2, w=8, angle=0, jitter=0.04, length={50, 140}, mj=0.12, at={GAT["seat/bench:e"]}})
if GP["seat/bench:s"] then lay(G("seat/bench:s"), BENCH_F, {passes=2, w=4, angle=math.pi / 2, at={GAT["seat/bench:s"]}}) end
cushm = G("seat/cushion:top")
local c = P(0.28, 2.4, 0.53)
dentm = ellipse(c[1], c[2], 50, 9):soften(8) * cushm
lay(cushm - dentm:shrink(2), RED_L, {passes=2, w=6, angle=0, jitter=0.05, length={30, 90}, mj=0.06, at={GAT["seat/cushion:top"], P(0.28, 1.3, 0.53)}})
lay(dentm, RED_D, {passes=2, w=5, angle=0, jitter=0.05, length={14, 40}, piles={{RED_D, 1}, {RED_L, 0.5}}, mj=0.1, at={c}})
lay(G("seat/cushion:e", "seat/cushion:s"), RED_D, {passes=2, w=3, angle=0, length={30, 90}, jitter=0.02, at={GAT["seat/cushion:e"]}})
