-- PAST THE FENCE, and outside it to the west: land in the sun, paler than the yard. Nothing is drawn on it.
BEYOND = pile{{"lead white", 16}, {"Naples yellow", 0.5}, {"yellow ochre", 0.15}, {"viridian", 0.06}, name="past the fence"}
BEYOND_B = pile{{"lead white", 16}, {"Naples yellow", 0.4}, {"cobalt blue", 0.06}, {"viridian", 0.08}, {"yellow ochre", 0.1}, name="past the fence, cooler"}
farm = G("ydfar/beyond", "ydfar/outside")
function far_land() lay(farm, BEYOND, {w=12, angle=0, jitter=0.04, length={40, 120}, mj=0.03, piles={{BEYOND, 1}, {BEYOND_B, 0.6}}}) end
far_land()
