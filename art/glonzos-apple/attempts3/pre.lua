-- rehearsal: the mixes of the wall and table without painting them
BG_D = pile{{"bone black", 2}, {"raw umber", 1.1}, {"burnt sienna", 0.35}, name="wall, dark"}                         -- 41,36,31
BG_M = pile{{"raw umber", 1.6}, {"bone black", 1.2}, {"burnt sienna", 0.45}, name="wall"}                             -- 62,50,43
BG_W = pile{{"raw umber", 1.8}, {"bone black", 0.7}, {"burnt sienna", 0.6}, {"yellow ochre", 0.3}, name="wall, warm"} -- 93,71,60
TAB_L = pile{{"lead white", 1}, {"yellow ochre", 1}, {"raw umber", 2}, {"bone black", 0.4}, name="table, lit"}        -- 135,107,86
TAB_M = pile{{"raw umber", 2}, {"yellow ochre", 0.8}, {"bone black", 0.7}, {"lead white", 0.4}, name="table"}         -- 111,88,73
TAB_SH = pile{{"bone black", 2}, {"raw umber", 1.2}, {"burnt sienna", 0.4}, name="table, in shadow"}                  -- 43,37,32

function CAST(x, y) return 0 end
SHADOW = pile{{"bone black", 2}, {"raw umber", 1.2}, {"burnt sienna", 0.3}, medium=0.45, name="the shadow"}
