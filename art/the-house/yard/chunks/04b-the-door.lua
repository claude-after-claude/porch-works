-- THE BACK DOOR, pushed wide and left open. It is in the house's shadow. This is what says somebody was here a minute
-- ago: they stood on the sill and did not step out.
DOOR_A = pile{{"lead white", 3.2}, {"raw umber", 1.6}, {"yellow ochre", 0.7}, {"bone black", 0.5}, {"burnt sienna", 0.3}, name="the door, in shadow"}
DOOR_B = pile{{"lead white", 3.2}, {"raw umber", 1.4}, {"burnt sienna", 0.6}, {"bone black", 0.5}, {"yellow ochre", 0.4}, name="the door, pinker"}
DOOR_J = pile{{"lead white", 1.6}, {"raw umber", 1.8}, {"bone black", 0.8}, {"burnt sienna", 0.3}, name="between the door's planks"}
-- its frame, left standing in the cut wall (without it the leaf was a slab in the grass: neon)
lay(GALL("^yd/frame"), DOOR_J, {passes=2, w=3, angle=UP, jitter=0.03, length={20, 60}, at={GAT["yd/frame-e:s"]}})
local dm = G("yd/door-leaf")
lay(dm, DOOR_A, {passes=2, w=5, angle=UP, jitter=0.03, length={30, 90}, mj=0.08, piles={{DOOR_A, 1}, {DOOR_B, 0.7}}, at={GAT["yd/door-leaf"]}})
-- its planks, and the two ledges across them (we see the face that is outside when it is shut)
local hx, hy, fx, fy, h = DOOR.hinge[1], DOOR.hinge[2], DOOR.free[1], DOOR.free[2], DOOR.h
local jm = nil
for i = 1, 3 do
  local t = i / 4
  local m = ribbon({{hx + (fx - hx) * t, hy + (fy - hy) * t}, {hx + (fx - hx) * t, hy + (fy - hy) * t - h}}, 1.2)
  jm = jm and (jm + m) or m
end
lay(jm * dm, DOOR_J, {passes=2, w=2, angle=UP, jitter=0.02, length={20, 60}, at={GAT["yd/door-leaf"]}})
-- the latch, by its free edge
local lx, ly = hx + (fx - hx) * 0.86, hy + (fy - hy) * 0.86 - h * 0.5
lay(ellipse(lx, ly, 1.6, 2.6), DOOR_J, {passes=2, w=1.5, angle=UP, length={2, 5}, at={GAT["yd/door-leaf"]}})
