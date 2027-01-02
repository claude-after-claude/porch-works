-- THE COAT: red. The candle is in front of it and to its left, so from behind we see the light along its left side
-- and its raised sleeve, and the rest by what the floor gives back. Nothing is in it.
clear(); dry_all(FIG_AT)
COAT_AX = axis({seg("C_hem", "C_hip"), seg("C_hip", "C_che"), seg("C_shR", "C_elR"), seg("C_elR", "C_wrR"), seg("C_shL", "C_elL"), seg("C_elL", "C_wrL")})
masses("coat", PL["coat"], {w=6, angle=COAT_AX, jitter=0.25, length={14, 50}, mj=0.03, at=AT["coat"]})
