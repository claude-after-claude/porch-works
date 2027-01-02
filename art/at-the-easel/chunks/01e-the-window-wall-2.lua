clear()
lay(PM["walle"] * rect(758, 0, 242, 800), PLN["walle"].BP[2], WOPT_E)
if PM["wallw"] then lay(PM["wallw"], PLN["wallw"].BP[2], {w=15, angle=UP, jitter=0.3, length={12, 32}, mj=0.02, piles=plane_piles("wallw", 1), at=AT["wallw"]}) end
