-- THE SUN ON THE FLOOR: three patches, one from each window, the same boards in the light. Sharp at every edge: this
-- is the one hard-edged light in the house. Laid on the bare ground, never over the dark floor.
shadem = nil
sunm = G("studio/sun0", "studio/sun1", "studio/sun2")
function the_sun() lay(sunm, SUN_A, {w=10, angle=BOARD, jitter=0.03, length={30, 85}, mj=0.1, piles={{SUN_A, 1}, {SUN_B, 0.8}}}) end
the_sun()
dry_all({GAT["studio/sun0"], GAT["studio/sun1"], GAT["studio/sun2"]})
the_sun()
sunm = nil
