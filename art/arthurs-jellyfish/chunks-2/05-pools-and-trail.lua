-- Where the light pools: the second gold in the upper halves of the three folds nearest the way it is going, and the
-- palest only at the crown and in two knots. (The first build had a trail here: the bell twice more behind itself.
-- arthur: that is an echo of the shape. The trail is now in every point; see step 03.)
pool = (fold(-66, 42, -62, -44, 13) + fold(-6, 34, -8, -52, 11) + fold(-114, 50, -108, -24, 8)) * ellipse(tip(-25, -62)[1], tip(-25, -62)[2], 92, 62):soften(40) * screen
points(pool:map(function(v) return v > 0.05 and 1 or 0 end), {pile=G2, width=3.2, coverage=function(x, y) return 0.9 * pool:at(x, y) * broken:at01(x + 60, y) ^ 2 end,
        pressure={0.5, 0.9}, cluster=0.35, clip=screen, seed=13})
local a, b, c = tip(-10, -106), tip(-60, -56), tip(-8, -40)
knots = (ellipse(a[1], a[2], 24, 13) + ellipse(b[1], b[2], 9, 16) + ellipse(c[1], c[2], 9, 18)):soften(10) * screen
points(knots:map(function(v) return v > 0.05 and 1 or 0 end), {pile=G1, width=3.0, coverage=function(x, y) return 0.8 * knots:at(x, y) end,
        pressure={0.5, 0.9}, clip=screen, seed=14})
