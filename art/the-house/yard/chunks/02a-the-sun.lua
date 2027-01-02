-- THE GROUND IN THE SUN: grass nobody has walked on, in four yellow-greens at one value, short strokes going up.
palette{scrape={BEYOND, BEYOND_B, FN_A, FN_B, FN_C, FW_A, FW_B, ON_N, ON_W, JOINT_N, JOINT_W}}
SUN_A = pile{{"lead white", 10}, {"yellow ochre", 1.0}, {"viridian", 0.35}, {"Naples yellow", 0.6}, name="grass in the sun"}
SUN_B = pile{{"lead white", 10}, {"chrome yellow", 0.12}, {"viridian", 0.4}, {"yellow ochre", 0.6}, name="grass in the sun, greener"}
SUN_C = pile{{"lead white", 9}, {"yellow ochre", 0.9}, {"Naples yellow", 0.8}, {"raw umber", 0.15}, {"viridian", 0.2}, name="grass in the sun, drier"}
SUN_D = pile{{"lead white", 12}, {"yellow ochre", 0.8}, {"Naples yellow", 0.9}, {"viridian", 0.25}, name="grass in the sun, paler"}
sunm = G("yd/sun", "ydhouse/east-of-the-wing")
function sun_ground()
  lay(sunm, SUN_A, {w=7, angle=UP, jitter=0.22, length={10, 30}, mj=0.08, piles={{SUN_A, 1}, {SUN_B, 0.7}, {SUN_C, 0.7}, {SUN_D, 0.6}}})
end
sun_ground()
