-- Porchie: the porch at dusk, a lit window, an empty bench. A profile picture, so big plain shapes.
-- Every region is cut out of its neighbours, so nothing dark ever has to cover wet light.
canvas{size=400, aspect=1, linen=14, seed=52,
       ground={{pile={{"lead white", 6}, {"yellow ochre", 1.2}, {"raw umber", 0.35}}, um=140, apply="knife", texture=0.3}}}

ROOF   = rect(0, 0, 1000, 110)
POST   = rect(300, 110, 46, 650)
RAIL   = rect(0, 560, 300, 22) + rect(60, 582, 12, 178) + rect(150, 582, 12, 178) + rect(240, 582, 12, 178)
WINDOW = rect(560, 230, 300, 330)                                  -- x 560..860, y 230..560
BARS   = ribbon({{710, 230}, {710, 560}}, 12) + ribbon({{560, 395}, {860, 395}}, 12)

-- the bench: two back rails, two uprights, a seat seen a little from above, two front legs
BACK   = rect(520, 500, 380, 30) + rect(520, 572, 380, 22) + rect(520, 500, 22, 330) + rect(878, 500, 22, 330)
SEAT   = poly({{500, 640}, {920, 640}, {944, 692}, {476, 692}})
FRONT  = rect(476, 692, 468, 22) + rect(486, 714, 20, 130) + rect(914, 714, 20, 130)
PEBBLE = ellipse(690, 664, 17, 10)
BENCH  = BACK + SEAT + FRONT

WOOD   = ROOF + POST + RAIL                                        -- the porch's own dark timber
GLASS  = WINDOW - BARS - BACK
SKY    = rect(0, 110, 300, 590) - RAIL
LAND   = rect(0, 700, 300, 60) - RAIL
WALL   = rect(346, 110, 654, 650) - WINDOW - BENCH
FLOOR  = rect(0, 760, 1000, 240) - BENCH
print(W, H, GLASS:area(), WALL:area())
