if HE_IS_HERE then
-- his T-shirt, and the shirt worn open over it: its fronts hang plumb off a chest that leans
clear(); dry_all(AT["jeans"])
masses("tee", PL["tee"], {w=3.5, angle=UP, jitter=0.3, length={8, 26}, at=AT["tee"]})
SHIRT_AX = axis({seg("J_pelvis", "J_chest"), seg("J_shL", "J_elL"), seg("J_elL", "J_wrL"), seg("J_shR", "J_elR"), seg("J_elR", "J_wrR")})
masses("shirt", PL["shirt"], {w=5.5, angle=SHIRT_AX, jitter=0.25, length={14, 48}, mj=0.03, at=AT["shirt"]})
end
