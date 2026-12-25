clear()
lay(WALL * rect(749, 0, 251, 800), W0, WOPT)
-- past the end of the wall: the night over the street
lay(NIGHT_M, NIGHT0, {w=14, angle=UP, jitter=0.3, length={30, 100}, mj=0.08, piles={{NIGHT0, 1}, {NIGHT1, 0.5}}, at={{985, 300}}})
