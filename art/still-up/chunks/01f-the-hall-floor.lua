-- the hall's floor with the lamp's light on it, the mat, and post on the mat
clear()
masses("hallfloor", PL["hallfloor"], {w=7, angle=UP, jitter=0.1, length={20, 70}, mj=0.04, at=AT["hallfloor"]})
lose_edges("hallfloor", PL["hallfloor"], {r=3.0, w=6, bw=3, angle=0, length={6, 16}, at=AT["hallfloor"]})
lay(MSO["mat"], PL["mat"][1], {w=4, angle=0, jitter=0.1, length={10, 30}, at=AT["mat"]})
lay(MSO["env"], ENVP, {w=2.5, angle=0, length={6, 16}, at=AT["mat"]})
