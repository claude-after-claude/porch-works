-- Porchie, third painting. The first two were a front view of five separate things. This one has a
-- place to stand: on the porch, near one end, looking along it. Everything runs to one point at eye
-- level (VP). The window is on the house wall to the right; its light is one shape that lies across
-- the floor, the bench and the posts. Things are cut off by the frame.
canvas{size=400, aspect=1, linen=14, seed=54,
       ground={{pile={{"lead white", 6}, {"yellow ochre", 1.2}, {"raw umber", 0.35}}, um=140, apply="knife", texture=0.3}}}
VPX, VPY = 300, 460
CEIL  = poly({{32, 0}, {607, 0}, {380, 340}, {230, 340}})
ENDW  = rect(230, 340, 150, 230)                                       -- the far end, open to the dusk
LEFT  = poly({{0, 0}, {32, 0}, {230, 340}, {230, 570}, {0, 931}})       -- the open side, seen along its length
FLOOR = poly({{0, 931}, {230, 570}, {380, 570}, {693, 1000}, {0, 1000}})
WALL  = poly({{380, 340}, {607, 0}, {1000, 0}, {1000, 1000}, {693, 1000}, {380, 570}})
WINO  = outline{{480, 325, "c"}, {680, 175, "c"}, {680, 506, "c"}, {480, 482, "c"}, closed=true, char="firm", amount=0.5, seed=5}
GLASS = WINO:mask()
OPEN  = ENDW + LEFT
SKYM  = OPEN * rect(0, 0, 1000, 462)
LANDM = OPEN * rect(0, 462, 1000, 540)
GLOW  = GLASS:grow(12):blur(80)                                         -- how much of the window's light a spot gets
PATCH = poly({{436, 694}, {334, 694}, {300, 1000}, {620, 1000}}):blur(28)   -- where it lies on the floor
print(W, H, GLASS:area(), GLOW:at(580, 370), GLOW:at(760, 300), GLOW:at(950, 800), PATCH:at(450, 850), PATCH:at(150, 900))
