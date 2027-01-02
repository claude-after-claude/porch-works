-- THE WALL AND THE WINDOW. A tone map first: the window is the lightest thing in the picture and the wall it is in
-- is the darkest large mass, because the light is in it. The wall is quiet and even, a little lighter low down
-- where the table throws light back up. The window's own depth (the reveals, the sill) is the half-tone between.
WALL_DK = pile{{"lead white", 3}, {"raw umber", 1.4}, {"bone black", 0.8}, name="wall, dark"}                      -- 111,100,99
WALL_LT = pile{{"lead white", 4.2}, {"raw umber", 1.4}, {"bone black", 0.65}, name="wall, low down"}             -- 125,113,112
GLASS_C = pile{{"lead white", 10}, {"cobalt blue", 0.008}, name="the day, high"}                                 -- about 222,223,229
GLASS_W = pile{{"lead white", 10}, {"yellow ochre", 0.05}, {"Naples yellow", 0.07}, name="the day, low"}
REVEAL = pile{{"lead white", 8}, {"raw umber", 0.55}, {"bone black", 0.12}, {"yellow ochre", 0.12}, name="reveal"} -- about 190,178,168
SILLP = pile{{"lead white", 10}, {"raw umber", 0.2}, {"yellow ochre", 0.08}, name="sill"}                         -- 225,211,198
BARP = pile{{"lead white", 7}, {"raw umber", 0.7}, {"bone black", 0.25}, name="glazing bar"}
local TOPH = 0.62
function up(m, d) return P3(m, d, TOPH) end
glassm = poly{P3(WL, GLASS_D, SILL_H), P3(WR, GLASS_D, SILL_H), up(WR, GLASS_D), up(WL, GLASS_D)}
revl = poly{P3(WL, WALL_D0, SILL_H), P3(WL, GLASS_D, SILL_H), up(WL, GLASS_D), up(WL, WALL_D0)}
revr = poly{P3(WR, GLASS_D, SILL_H), P3(WR, WALL_D0, SILL_H), up(WR, WALL_D0), up(WR, GLASS_D)}
sillm = poly{P3(WL - 0.035, TABLE_D, SILL_H), P3(WR + 0.035, TABLE_D, SILL_H), P3(WR, GLASS_D, SILL_H), P3(WL, GLASS_D, SILL_H)}
sillf = poly{P3(WL - 0.035, TABLE_D, SILL_H), P3(WR + 0.035, TABLE_D, SILL_H), P3(WR + 0.035, TABLE_D, SILL_H - 0.03), P3(WL - 0.035, TABLE_D, SILL_H - 0.03)}
opening = poly{P3(WL, WALL_D0, SILL_H), P3(WR, WALL_D0, SILL_H), up(WR, WALL_D0), up(WL, WALL_D0)}
wallm = rect(0, 0, 1000, FAR + 3) - opening - sillm
function low(x, y) return clamp((y - 250) / (FAR - 250), 0, 1) end
work(wallm, {hand="body", tool="filbert 20", pile=WALL_DK, piles={{WALL_DK, function(x, y) return 1.15 - low(x, y) end}, {WALL_LT, function(x, y) return 0.15 + low(x, y) end}},
             coverage=2.6, clip=true, angle=math.pi / 2, angle_jitter=0.05, length={140, 300}, mix_jitter=0.03, fill=true})
blend(wallm, {angle=math.pi / 2})
