-- THE DUCK, looking at the falling water. Masses, then finer, then twice over dry paint with the finest reading.
clear(); dry_all(WATER_AT); group_mixes(F.duck)
fur(DUCKM, F.duck, F.duck.mass, {w=3, length={5, 14}, at=DUCK_AT})
fur(DUCKM, F.duck, F.duck.fine, {w=1.7, length={4, 10}, at=DUCK_AT})
for pass = 1, 2 do fur(DUCKM, F.duck, F.duck.all, {w=1.1, length={1.5, 4.5}, cov=2.4, kind="round", flow=FLOW2, jitter=0.2, at=DUCK_AT}) end
