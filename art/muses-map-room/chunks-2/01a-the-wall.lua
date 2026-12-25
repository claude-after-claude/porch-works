-- THE WALL OF PIGEONHOLES, floor to ceiling: the darkest large mass. The dividers a step above the holes where the
-- map throws light back up at them, and lost into the holes higher up and off to the sides.
HOLE_D = pile{{"bone black", 3}, {"raw umber", 1}, name="a hole, unlit"}                                                    -- 28,26,22
HOLE_L = pile{{"bone black", 2.5}, {"raw umber", 2}, {"burnt sienna", 0.3}, {"lead white", 0.3}, name="a hole, lit a little"}  -- 52,46,41
WOOD_D = pile{{"bone black", 2.6}, {"raw umber", 1.6}, {"burnt sienna", 0.2}, name="divider, unlit"}
WOOD_L = pile{{"bone black", 1.0}, {"raw umber", 2}, {"burnt sienna", 0.9}, {"lead white", 0.6}, name="divider, lit"}        -- 84,68,62
WOOD_G = pile{{"lead white", 2.6}, {"yellow ochre", 1.4}, {"raw umber", 1.6}, {"bone black", 0.3}, name="divider, in the glare"}
FLOOR = pile{{"bone black", 3}, {"raw umber", 0.8}, {"lead white", 0.1}, name="floor"}
wallm = everywhere() - tablem
floorm = mask(function(x, y) local a, z = on_wall(x, y); return (z < 0) and 1 or 0 end) - tablem
-- the dividers first, over the whole wall
work(wallm - floorm, {hand="body", tool="filbert 18", pile=WOOD_D, piles={{WOOD_D, function(x, y) return 1.05 - G(x, y) end}, {WOOD_L, function(x, y) return 0.9 * G(x, y) end}, {WOOD_G, function(x, y) return 4.5 * near_bulb(x, y) ^ 1.3 end}},
                      coverage=2.4, clip=true, angle=math.pi / 2, length={120, 260}, mix_jitter=0.03, fill=true})
blend(wallm - floorm, {angle=math.pi / 2})
work(floorm, {hand="body", tool="filbert 18", pile=FLOOR, coverage=2.4, clip=true, angle=0, length={120, 260}, fill=true})
blend(floorm:grow(8) - tablem, {angle=0})
