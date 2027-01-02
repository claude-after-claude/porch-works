-- THE HALL, through the door: the far wall, the back door open on the yard at night, the foot of the stairs, the floor
-- with the lamp's light on it (the lamp is on its table to the left, out of sight), the mat, and post on the mat
clear(); dry_all(WALL_AT)
masses("hallfar", PL["hallfar"], {w=8, angle=UP, jitter=0.2, length={20, 70}, mj=0.04, at=AT["hallfar"]})
lay(MSO["backdoor"], YARD, {w=6, angle=UP, length={20, 60}, mj=0.06, piles={{YARD, 1}, {NIGHT1, 0.6}}, at=AT["hallfar"]})
masses("stairside", PL["stairside"], {w=6, angle=UP, jitter=0.15, length={16, 50}, at=AT["stairside"]})
masses("riser", PL["riser"], {w=4, angle=0, jitter=0.1, length={10, 30}, at=AT["riser"]})
masses("tread", PL["tread"], {w=3, angle=0, jitter=0.1, length={8, 24}, at=AT["tread"]})
