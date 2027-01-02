-- THE WINDOW WALL (east), on the right: nearer the candle at its near end, so its light climbs toward us
clear()
WOPT_E = {w=15, angle=UP, jitter=0.3, length={12, 32}, mj=0.02, piles=plane_piles("walle", 1), at=AT["walle"]}
lay(PM["walle"] * rect(0, 0, 762, 800), PLN["walle"].BP[2], WOPT_E)
