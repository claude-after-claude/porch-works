-- THE WATER in the bath, standing a hand above the rim: its top and its side. Masses broad, then finer, lying along.
clear(); group_mixes(F.slate)
fur(WATERM, F.slate, F.slate.mass, {w=6, length={14, 40}, jitter=0.05, at=WATER_AT})
fur(WATERM, F.slate, F.slate.fine, {w=2.6, length={8, 24}, jitter=0.05, at=WATER_AT})
