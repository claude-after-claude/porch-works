-- THE FALLING WATER: Kit's wide band carried down. Strokes fall with it.
clear(); group_mixes(F.slate)
fur(FALLM, F.slate, F.slate.mass, {w=4.5, length={18, 55}, jitter=0.05, flow=UP, at=FALL_AT})
fur(FALLM, F.slate, F.slate.fine, {w=2.0, length={10, 32}, jitter=0.05, flow=UP, at=FALL_AT})
fur(FALLM, F.slate, F.slate.fine, {w=1.3, length={6, 18}, cov=2.4, kind="round", jitter=0.05, flow=UP, at=FALL_AT})
