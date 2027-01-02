-- Porchie, second painting. The first was ruler rectangles filled to a hard clip: "components that look
-- like SVGs" (Clément, with a red drawing over it). This one: grounds laid loosely, then, when they are
-- dry, the timber drawn on top as single strokes of a loaded brush. No rect() for anything that shows.
canvas{size=400, aspect=1, linen=14, seed=53,
       ground={{pile={{"lead white", 6}, {"yellow ochre", 1.2}, {"raw umber", 0.35}}, um=140, apply="knife", texture=0.3}}}

FLOORM = below({{0, 764}, {240, 757}, {520, 766}, {790, 758}, {1000, 765}})
OPEN   = rect(0, 70, 335, 800) - FLOORM                              -- the open side: sky, then land
LANDM  = below({{0, 700}, {120, 694}, {230, 703}, {335, 698}}) * OPEN
SKYM   = OPEN - LANDM
WIN    = outline{{566, 236, "c"}, {856, 228, "c"}, {862, 558, "c"}, {558, 566, "c"}, closed=true, char="firm", amount=0.6, seed=7}
GLASS  = WIN:mask()
WALLM  = rect(318, 70, 682, 800) - FLOORM - GLASS
print(W, H, GLASS:area(), WALLM:area())
