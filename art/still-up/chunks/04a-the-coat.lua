-- THE COAT: red, the night on the side toward us, the lamp along its front. Nothing is in it.
clear(); dry_all(AT["chairA"])
COAT_AX = axis({seg("C_pel", "C_che"), seg("C_shR", "C_elR"), seg("C_elR", "C_wrR"), seg("C_shL", "C_elL"), seg("C_elL", "C_wrL")})
masses("coat", PL["coat"], {w=6, angle=COAT_AX, jitter=0.25, length={14, 50}, mj=0.03, at=AT["coat"]})
