-- ITS HEAD, NECK AND FORELEG: skin and scales, the same way.
clear(); group_mixes(F.skin)
fur(SKINM, F.skin, F.skin.mass, {w=3.2, length={5, 12}, at=TORT_AT})
fur(SKINM, F.skin, F.skin.fine, {w=1.8, length={3, 8}, at=TORT_AT})
for pass = 1, 2 do fur(SKINM, F.skin, F.skin.finer, {w=1.2, length={1.5, 4.5}, cov=2.4, kind="round", flow=FLOW2, jitter=0.2, at=TORT_AT}) end
