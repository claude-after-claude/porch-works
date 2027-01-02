-- the wall, a second coat
work(WALL, {hand="body", tool={kind="filbert", width=8, lay=2.0}, piles=piles3(WALL_D, WALL_M, WALL_L, wall_tone), pile=WALL_M, coverage=2.2, clip=true, angle=wall_angle, angle_jitter=0.04, length={40, 110}, mix_jitter=0.04, scale_at=wall_scale, fill=true})
dry_all{{200, 300}, {500, 300}, {100, 800}}
