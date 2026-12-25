dry_all({CP(0, -0.21, 0.88), CP(0, 0, 0.45)})
-- the red cloth over the back: one shape, its hem not level; a darker red where it turns under
clothm = poly({CP(-0.18, -0.21, 0.93), CP(0.14, -0.21, 0.93), CP(0.15, -0.20, 0.70), CP(0.12, -0.19, 0.52), CP(0.02, -0.19, 0.56), CP(-0.08, -0.19, 0.49), CP(-0.17, -0.20, 0.58)}, true)
lay(clothm, RED_L, {w=7, angle=math.pi / 2, at={CP(-0.02, -0.2, 0.75)}, piles={{RED_L, 1}, {RED_D, function(x, y) return 1.6 * clamp((y - CP(0, -0.2, 0.62)[2]) / 30, 0, 1) end}}})
