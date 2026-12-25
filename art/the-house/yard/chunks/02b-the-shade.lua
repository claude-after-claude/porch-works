-- THE HOUSE'S SHADOW on the grass: the low rooms' along the wall, and the tall wing's reaching most of the way to the
-- tree. Three grey-greens at one value, darker toward the wall. Outside the west fence, the fence's own shadow.
SH_A = pile{{"lead white", 3.0}, {"viridian", 0.9}, {"raw umber", 0.7}, {"yellow ochre", 0.8}, {"bone black", 0.35}, name="grass in the house's shadow"}
SH_B = pile{{"lead white", 3.0}, {"viridian", 0.8}, {"cobalt blue", 0.2}, {"raw umber", 0.6}, {"bone black", 0.4}, {"yellow ochre", 0.4}, name="grass in shadow, bluer"}
SH_C = pile{{"lead white", 3.0}, {"viridian", 0.6}, {"raw umber", 1.0}, {"yellow ochre", 0.9}, {"bone black", 0.3}, name="grass in shadow, warmer"}
SH_NEAR = pile{{"lead white", 2.0}, {"viridian", 0.9}, {"raw umber", 0.9}, {"bone black", 0.7}, {"yellow ochre", 0.5}, name="grass in shadow, by the wall"}
SH_FAR = pile{{"lead white", 3.8}, {"viridian", 0.9}, {"raw umber", 0.6}, {"yellow ochre", 0.8}, {"bone black", 0.25}, name="grass in shadow, at its far edge"}
shadem = G("yd/house-shade", "yd/stair-shadow", "ydfar/fence-shadow", "ydfar/house-shade-outside", "ydhouse/round-the-side")
function shade_ground()
  -- how far out from the wall, 0 at the wall and 1 at the shadow's far edge
  local function out(x, y) local X, Y = FLOOR(x, y); return clamp((Y - 8.14) / 4.5, 0, 1) end
  work(shadem, {hand="body", tool={kind="filbert", width=7, lay=2.3}, pile=SH_A,
    piles={{SH_A, 1}, {SH_B, 0.7}, {SH_C, 0.7}, {SH_NEAR, function(x, y) return 0.004 + 2.0 * (1 - out(x, y)) ^ 2 end}, {SH_FAR, function(x, y) return 0.004 + 1.6 * out(x, y) ^ 2 end}},
    coverage=2.8, clip=true, angle=UP, angle_jitter=0.22, length={10, 30}, mix_jitter=0.08, fill=true})
end
shade_ground()
