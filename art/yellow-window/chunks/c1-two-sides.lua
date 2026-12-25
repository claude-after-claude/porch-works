function R(x0, y0, x1, y1) return rect(x0, y0, x1 - x0, y1 - y0) end
function lay(m, p, ang, cov, len) work(m, {pile=p, hand="body", angle=ang, angle_jitter=0.15, fill=true, coverage=cov or 2.6, length=len or {40, 130}}) end
PW, GAP = 470, 60                      -- each panel is 470 wide, with bare ground between them
BX0, BY0, BX1, BY1 = 160, 150, 310, 350   -- the blind, in panel coordinates
FLOOR = 470
yellow = pile{{"Naples yellow", 3}, {"cadmium yellow", 1}, {"lead white", 1.4}, {"yellow ochre", 0.5}, name="yellow"}

-- LEFT: the street. A dark wall, a darker door, wet pavement.
night = pile{{"ultramarine blue", 2}, {"bone black", 1.6}, {"rose madder", 0.4}, {"lead white", 0.35}, name="night"}
door = pile{{"bone black", 2}, {"ultramarine blue", 1}, {"raw umber", 1}, name="door"}
pave = pile{{"ultramarine blue", 1.2}, {"bone black", 1}, {"lead white", 1.3}, {"raw umber", 0.6}, name="pave"}
blindL = R(BX0, BY0, BX1, BY1)
lay(R(0, 0, PW, FLOOR) - blindL, night, math.pi / 2)
lay(R(360, 250, 440, FLOOR), door, math.pi / 2, 2.2, {30, 90})
lay(R(0, FLOOR, PW, H), pave, 0)

-- RIGHT: the room. A lamplit wall, a wooden floor, an armchair, and the lamp itself, which is brighter than anything else in it.
ox = PW + GAP
wall = pile{{"lead white", 4}, {"yellow ochre", 1.6}, {"red earth", 0.55}, {"Naples yellow", 1}, name="wall"}
floor_ = pile{{"burnt sienna", 2}, {"raw umber", 1.2}, {"lead white", 1.2}, {"yellow ochre", 0.6}, name="floor"}
chair = pile{{"red earth", 2}, {"burnt sienna", 1}, {"ultramarine blue", 0.4}, name="chair"}
shade = pile{{"lead white", 5}, {"Naples yellow", 1.2}, {"lemon chrome", 0.25}, name="shade"}
iron = pile{{"bone black", 2}, {"raw umber", 1}, name="iron"}
blindR = R(ox + BX0, BY0, ox + BX1, BY1)
lay(R(ox, 0, W, FLOOR) - blindR, wall, math.pi / 2)
lay(R(ox, FLOOR, W, H), floor_, 0)
lay(R(ox + 30, 400, ox + 130, 520), chair, math.pi / 2, 2.6, {25, 70})        -- the armchair: a back, a seat, an arm
lay(R(ox + 30, 330, ox + 60, 410), chair, math.pi / 2, 2.6, {25, 70})
lay(R(ox + 120, 430, ox + 150, 520), chair, math.pi / 2, 2.6, {25, 70})
lay(R(ox + 392, 300, ox + 400, 530), iron, math.pi / 2, 2.4, {30, 80})         -- the lamp's stem and foot
lay(R(ox + 372, 524, ox + 420, 536), iron, 0, 2.4, {20, 40})
local sp = poly({{ox + 366, 300}, {ox + 426, 300}, {ox + 412, 232}, {ox + 380, 232}})
lay(sp, shade, math.pi / 2, 3, {20, 60})

-- THE SAME YELLOW, twice: one pile, one size, one handling.
lay(blindL, yellow, math.pi / 2, 3.0, {40, 120})
lay(blindR, yellow, math.pi / 2, 3.0, {40, 120})
-- and what a lit window does to a wet street: a little of the same yellow, dragged down the pavement under it
drag = pile{{"Naples yellow", 3}, {"cadmium yellow", 1}, {"lead white", 1.4}, {"yellow ochre", 0.5}, thinner=0.45, name="drag"}
lay(R(BX0 + 15, FLOOR + 12, BX1 - 15, H - 20), drag, math.pi / 2, 1.2, {60, 130})
