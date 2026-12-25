-- THROUGH THE BACK DOOR: the yard. The eaves shade the ground by the sill; beyond it the sun has everything, and what
-- grew there on the days nobody looked out of the window stands taller than the shade, so its tops are lit.
YSHADE = pile{{"lead white", 2.2}, {"viridian", 0.9}, {"raw umber", 0.7}, {"yellow ochre", 0.8}, {"bone black", 0.35}, name="yard, in the eaves' shade"}
YSUN = pile{{"lead white", 7}, {"yellow ochre", 1.0}, {"viridian", 0.4}, {"Naples yellow", 0.6}, name="yard, in the sun"}
GSHADE = pile{{"viridian", 1.4}, {"raw umber", 0.7}, {"yellow ochre", 0.7}, {"bone black", 0.6}, {"lead white", 0.8}, name="growth, in shade"}
GSHADE2 = pile{{"viridian", 1.8}, {"yellow ochre", 0.9}, {"bone black", 0.7}, {"lead white", 0.6}, name="growth, in shade, greener"}
GSUN = pile{{"lead white", 8}, {"chrome yellow", 0.35}, {"viridian", 0.4}, {"yellow ochre", 0.5}, name="growth, its tops in the sun"}
GSUN2 = pile{{"lead white", 5}, {"chrome yellow", 0.3}, {"viridian", 0.5}, {"yellow ochre", 0.6}, name="growth in the sun, deeper"}
PATH = pile{{"lead white", 5}, {"raw umber", 0.9}, {"yellow ochre", 0.4}, {"bone black", 0.2}, name="the path"}
yardm = G("yard/*")
sunline = P(5, 10.1, 0)[2]                    -- on the ground, the eaves' shadow ends here
ground_sun = yardm * above(function(x) return sunline end)
lay(yardm - ground_sun, YSHADE, {passes=2, w=6, at={GAT["yard/shade"]}})
lay(ground_sun, YSUN, {passes=2, w=6, at={{P(5, 10.25, 0)[1], P(5, 10.25, 0)[2]}}})
if GP["yard/path"] then lay(G("yard/path") - ground_sun, PATH, {passes=2, w=5, angle=math.pi / 2, at={GAT["yard/path"]}}) end
