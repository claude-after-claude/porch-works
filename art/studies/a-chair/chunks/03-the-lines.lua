-- THE LINES: where one thing lies over another. Blue-green round the yellow wood, dark where the wood passes over dark.
LINE = pile{{"viridian", 0.5}, {"cobalt blue", 0.3}, {"lead white", 1.2}, {"raw umber", 1}, name="the line"}
DARKL = pile{{"raw umber", 2}, {"Prussian blue", 0.15}, {"bone black", 0.8}, name="the dark line"}
line({{146, 0}, {142, 200}, {146, 420}, {150, 640}, {168, 684}, {205, 698}, {240, 682}, {254, 640}, {272, 470}, {300, 330}}, LINE, 7)
line({{304, 268}, {308, 120}, {306, 0}}, LINE, 7)
line({{304, 334}, {520, 252}, {760, 150}, {985, 44}}, LINE, 6)                 -- under the rung
line({{306, 272}, {520, 180}, {760, 76}, {940, -6}}, DARKL, 4.5)              -- over it, where it crosses the dark
line({{0, 60}, {70, 150}, {138, 250}}, LINE, 5)
line({{40, 0}, {110, 96}, {144, 150}}, LINE, 4)
line({{936, 40}, {934, 180}, {944, 262}, {972, 280}, {1000, 262}}, LINE, 6)
line({{524, 0}, {528, 30}, {556, 46}, {584, 30}, {586, 0}}, LINE, 5)
-- two knots
local kb = brush{kind="round", width=4, point=0.6, lay=1.6}
kb:reload(DARKL, 0.7); kb:gesture({{196, 318, 0.5}, {200, 328, 0.7}, {208, 322, 0.4}}, {}); kb:gesture({{208, 334, 0.5}, {214, 342, 0.6}, {218, 334, 0.3}}, {})
