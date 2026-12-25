-- One of the lines of water ran on over the boat's stern (out/crop-saucer-2.jpg): the boat is on the water, in front
-- of the reflection, and a line belonging to the reflection cannot cross it. Painted out with the hull's own shadow.
wait(5 * 24 * 60)
PAPER_S = pile{{"lead white", 5}, {"cobalt blue", 0.35}, {"raw umber", 0.6}, {"bone black", 0.15}, name="paper in shadow"}
PAPER_K = pile{{"lead white", 2.4}, {"cobalt blue", 0.4}, {"raw umber", 0.8}, {"bone black", 0.5}, name="paper, deep shadow"}
HULL = mix{{PAPER_S, 0.62}, {PAPER_K, 0.38}, name="hull where the line was"}
local fb = brush{kind="filbert", width=5.5, lay=1.8}
fb:reload(HULL, 1)
fb:stroke({{480, 903.4}, {497.5, 904}}, {pressure=0.75, ramps={0.1, 0.05}, clip=rect(474, 896, 24.5, 15)})
