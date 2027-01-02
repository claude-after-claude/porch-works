-- THE DARKS: the wall, the earth under the joists, every face turned from the lamp, the roofs across the street. One
-- passage, thin, over the warm ground, so that where two darks meet there is no line between them.
clear(); group_mixes(F.dark)
pass(DARKM * NOCAT, F.dark, F.dark.mass, {w=14, length={40, 140}, cov=1.7, soft=0.5, at=F.at.dark})
pass(DARKM * NOCAT, F.dark, F.dark.fine, {w=5, length={20, 80}, cov=2.0, soft=0.3, at=F.at.dark})
