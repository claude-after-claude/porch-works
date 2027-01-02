-- THE FLOOR: the candle's light lies on it round the stool and fails with distance. It has no edge, so it is part of
-- the plane: one passage, mixes weighted by how much light each place gets with nothing standing on it; strokes run
-- along the boards, away from us. Left half here.
clear()
BOPT = {w=9, angle=board_angle, jitter=0.04, length={14, 38}, mj=0.02, piles=plane_piles("floor", 1), at=AT["floor"]}
lay(PM["floor"] * rect(0, 0, 500, 800), PLN["floor"].BP[3], BOPT)
