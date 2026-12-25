-- THE TABLE AND THE PAGE, painted everywhere except my hand. The table is the low band; the hall's light reaches
-- its far end. The page is the second light of the picture.
palette{scrape={WALL_W, WALL_C, HALL, HALL_F, FLOOR, FLOOR_D, PATCH, PATCH_S, LEG, LEAF_L, BLUE_L}}
TABLE_F = pile{{"lead white", 4.5}, {"raw umber", 1.4}, {"burnt sienna", 0.35}, {"yellow ochre", 0.9}, name="table, far"}     -- about 180,150,122
TABLE_N = pile{{"lead white", 3}, {"raw umber", 1.8}, {"burnt sienna", 0.5}, {"yellow ochre", 0.8}, name="table, near"}       -- about 160,128,104
TABLE_S = pile{{"lead white", 7}, {"yellow ochre", 1.2}, {"raw umber", 0.5}, name="table, the hall's light on it"}            -- about 217,185,140
PAPER = pile{{"lead white", 10}, {"raw umber", 0.16}, {"yellow ochre", 0.03}, {"bone black", 0.02}, name="the top sheet"}
EDGE = pile{{"lead white", 8}, {"bone black", 0.5}, {"raw umber", 0.3}, name="the stack's side"}                             -- 148,146,149
SH_TABLE = pile{{"lead white", 2}, {"raw umber", 2}, {"bone black", 0.5}, {"burnt sienna", 0.3}, name="shadow on the table"}
SH_PAPER = pile{{"lead white", 9}, {"bone black", 0.35}, {"cobalt blue", 0.05}, {"raw umber", 0.15}, name="shadow on the sheet"}  -- 158,159,166
local FARY = PW(-0.3, 1.05, TZ)[2]
function near(x, y) return clamp((y - FARY) / (1250 - FARY), 0, 1) ^ 0.8 end
lit = poly{PW(-0.25, 1.05, TZ), PW(0.66, 1.05, TZ), PW(0.42, 0.62, TZ), PW(-0.48, 0.62, TZ)}:soften(40)
sheetm = poly{PAGE(-0.105, -0.148, STACK_H), PAGE(0.105, -0.148, STACK_H), PAGE(0.105, 0.148, STACK_H), PAGE(-0.105, 0.148, STACK_H)}
stack_side = poly{PAGE(-0.105, -0.148, 0), PAGE(0.105, -0.148, 0), PAGE(0.105, -0.148, STACK_H), PAGE(-0.105, -0.148, STACK_H)}
TM = tablem * NH - sheetm - stack_side
TABLE_OPT = {passes=1, w=18, angle=0.04, jitter=0.04, length={120, 300}, mj=0.05, at={{200, 950}, {700, 1000}, {150, 1200}, {600, 1200}},
    piles={{TABLE_F, function(x, y) return 1.1 - near(x, y) end}, {TABLE_N, function(x, y) return 0.1 + near(x, y) end}, {TABLE_S, function(x, y) return 0.9 * lit:at(x, y) end}}}
lay(TM, TABLE_F, TABLE_OPT)
