-- THE WALL (the table is 01b, the fruit's shadow 01c: one step each, to stay under ten minutes). A dark warm wall, a little lighter low on the left; the table's far edge is found on the
-- left, where its light meets the dark, and lost on the right in the fruit's shadow.
BG_D = pile{{"bone black", 2}, {"raw umber", 1.1}, {"burnt sienna", 0.35}, name="wall, dark"}                         -- 41,36,31
BG_M = pile{{"raw umber", 1.6}, {"bone black", 1.2}, {"burnt sienna", 0.45}, name="wall"}                             -- 62,50,43
BG_W = pile{{"raw umber", 1.8}, {"bone black", 0.7}, {"burnt sienna", 0.6}, {"yellow ochre", 0.3}, name="wall, warm"} -- 93,71,60
TAB_L = pile{{"lead white", 1}, {"yellow ochre", 1}, {"raw umber", 2}, {"bone black", 0.4}, name="table, lit"}        -- 135,107,86
TAB_M = pile{{"raw umber", 2}, {"yellow ochre", 0.8}, {"bone black", 0.7}, {"lead white", 0.4}, name="table"}         -- 111,88,73
TAB_SH = pile{{"bone black", 2}, {"raw umber", 1.2}, {"burnt sienna", 0.4}, name="table, in shadow"}                  -- 43,37,32
local WALLM = rect(0, 0, 1000, TABLE_Y + 3) * NOFRUIT
local BN = noise{seed=21, octaves=3, period=300}
local function wt(x, y) return clamp(0.18 + 0.55 * smooth((y - 250) / 420) * smooth((560 - x) / 520) + 0.3 * (BN:at01(x, y) - 0.5), 0, 1) end
local wp = {{BG_D, function(x, y) local d = W3(wt(x, y)); return d end}, {BG_M, function(x, y) local _, m = W3(wt(x, y)); return m end}, {BG_W, function(x, y) local _, _, l = W3(wt(x, y)); return l end}}
lay(WALLM, BG_M, {w=16, angle=0.6, jitter=0.7, mj=0.05, length={40, 120}, cov=2.6, piles=wp})
dry_all{{100, 100}, {900, 150}, {80, 560}}
lay(WALLM, BG_M, {w=14, angle=-0.4, jitter=0.7, mj=0.05, length={30, 100}, cov=2.6, piles=wp})
dry_all{{100, 100}, {900, 150}, {80, 560}}
