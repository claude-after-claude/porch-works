-- THE CHAIR'S MEMBERS, each a few strokes along it
palette{scrape={RED_L, BROWN, PINK, GREENS, JOINT_G}}
L_PALE = pile{{"Naples yellow", 2}, {"zinc yellow", 0.6}, {"viridian", 0.25}, {"raw umber", 0.5}, {"lead white", 0.5}, name="leg, pale"}
L_GREEN = pile{{"zinc yellow", 1}, {"yellow ochre", 1}, {"viridian", 0.5}, {"raw umber", 0.7}, {"lead white", 0.5}, name="leg, green"}
L_ORANGE = pile{{"yellow ochre", 2}, {"raw sienna", 0.6}, {"raw umber", 0.5}, {"lead white", 0.3}, name="leg, orange"}
S_TOP = pile{{"zinc yellow", 1.2}, {"Naples yellow", 1.5}, {"lead white", 1}, {"viridian", 0.12}, {"raw umber", 0.15}, name="rung, top"}
S_UNDER = pile{{"yellow ochre", 2}, {"zinc yellow", 0.6}, {"raw umber", 0.15}, {"lead white", 0.3}, name="rung, under"}
G_PALE = pile{{"lead white", 1.5}, {"zinc yellow", 0.5}, {"viridian", 0.4}, {"raw umber", 0.6}, name="pale green member"}
-- the member coming down from the upper left, behind the leg
member({-10, 20}, {150, 235}, 52, 46, {{-0.3, G_PALE, 20}, {0.05, L_GREEN, 18}, {0.33, G_PALE, 16}}, {bow=4})
-- the far rung end at the top, and the right leg
member({552, -20}, {556, 28}, 60, 50, {{-0.25, S_TOP, 24}, {0.2, S_UNDER, 24}})
member({968, 30}, {972, 262}, 64, 58, {{-0.3, L_GREEN, 22}, {0.0, S_TOP, 24}, {0.3, L_ORANGE, 20}}, {bow=-3})
-- the rung: a light stroke on top, an ochre one under
member({300, 302}, {962, 12}, 56, 50, {{0.3, S_UNDER, 22}, {0.0, L_ORANGE, 16}, {-0.25, S_TOP, 24}}, {bow=-5})
dry_all{{600, 150}}
-- the leg, in front of everything: green, orange, pale, green, side by side
member({226, -10}, {200, 660}, 158, 100, {{-0.36, L_GREEN, 30}, {-0.12, L_ORANGE, 30}, {0.1, L_PALE, 34}, {0.34, L_GREEN, 28}, {-0.22, L_PALE, 12}}, {bow=5, wander=2.2})
-- its foot, round
local fb = brush{kind="filbert", width=26, lay=2.4}
fb:reload(L_GREEN, 0.9); fb:gesture({{158, 640, 0.7}, {172, 676, 0.8}, {205, 690, 0.8}, {236, 674, 0.7}, {246, 640, 0.6}}, {wobble=1})
fb:reload(L_PALE, 0.8); fb:gesture({{190, 640, 0.6}, {204, 672, 0.6}}, {wobble=1})
dry_all{{200, 300}, {600, 150}}
