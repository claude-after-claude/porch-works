-- THE FAR WALL (north), with the door to the landing and the row of small pictures on it: the candle is three and a
-- half metres off, so the wall has a little of its light, more low down and toward the easel. One passage, no edge.
clear()
WOPT_N = {w=15, angle=UP, jitter=0.3, length={12, 32}, mj=0.02, piles=plane_piles("walln", 1), at=AT["walln"]}
lay(PM["walln"] * rect(0, 0, 262, 800), PLN["walln"].BP[2], WOPT_N)
