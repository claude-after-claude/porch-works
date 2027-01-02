-- THE COOL HALF-TONES: the sky, the street, and whatever faces the sky (the joists' tops, the porch's boards).
clear(); group_mixes(F.cool)
pass(COOLM * NOCAT, F.cool, F.cool.mass, {w=12, length={40, 140}, soft=0.5, at=F.at.cool})
pass(COOLM * NOCAT, F.cool, F.cool.fine, {w=4.5, length={16, 70}, soft=0.3, at=F.at.cool})
