-- what stands on the boards takes the door's light off them: the chairs' legs, the coat's skirt, his legs, the cup,
-- each thrown toward us. Two flat tones, the deep and the half; no softening (softened, they were clouds).
clear(); dry_all(BOARD_AT)
SH_AX = board_angle
SHP = {{pile=BP[1], piles=floor_piles(0.2)}, {pile=BP[2], piles=floor_piles(0.68)}}
masses("shadow", SHP, {w=6, angle=SH_AX, jitter=0.05, length={14, 40}, mj=0.02, over=FIG, at=AT["shadow"]})
