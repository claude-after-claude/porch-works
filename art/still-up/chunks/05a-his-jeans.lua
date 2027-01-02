if HE_IS_HERE then
-- HIM. His jeans and shoes.
clear(); dry_all(AT["chairB"])
JEANS_AX = axis({seg("J_hipL", "J_kneeL"), seg("J_kneeL", "J_ankL"), seg("J_hipR", "J_kneeR"), seg("J_kneeR", "J_ankR")})
masses("jeans", PL["jeans"], {w=5, angle=JEANS_AX, jitter=0.2, length={14, 46}, mj=0.03, at=AT["jeans"]})
lose_edges("jeans", PL["jeans"], {r=2.2, w=5, bw=2.6, angle=JEANS_AX, at=AT["jeans"]})
masses("shoes", PL["shoes"], {w=3.5, angle=0, jitter=0.2, length={10, 30}, at=AT["shoes"]})
lose_edges("shoes", PL["shoes"], {r=1.8, w=4, angle=0, at=AT["shoes"]})
end
