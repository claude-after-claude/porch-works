-- THE STUDIO'S OUTSIDE STAIR, down the wing's north wall from the landing: the way up, so that the house is a loop.
-- Most of it is in the wing's shadow; the sun has the lower treads and risers.
palette{scrape={CROWN_D, CROWN_M, CROWN_L, WEED_D, WEED_L, STRAW, HEAD, G_SH, G_SH2}}
TREAD_SH = pile{{"lead white", 3.2}, {"raw umber", 1.5}, {"yellow ochre", 0.6}, {"burnt sienna", 0.3}, {"bone black", 0.3}, name="a tread in the shade"}
TREAD_SUN = pile{{"lead white", 8}, {"yellow ochre", 1.3}, {"Naples yellow", 0.8}, {"raw umber", 0.3}, name="a tread in the sun"}
RISER_SH = pile{{"raw umber", 2.2}, {"yellow ochre", 0.8}, {"lead white", 0.9}, {"bone black", 0.7}, {"burnt sienna", 0.3}, name="a riser in the shade"}
RISER_SUN = pile{{"lead white", 5}, {"yellow ochre", 2}, {"burnt sienna", 0.5}, {"raw umber", 0.3}, name="a riser in the sun"}
FLANK = pile{{"raw umber", 2.2}, {"bone black", 1.3}, {"yellow ochre", 0.4}, {"lead white", 0.4}, name="the stair's flank, where the wall is cut"}
local tops = GALL("^yd/stair%d+:top$") + G("yd/landing:top")
local tsun = GALL("^yd/stair%d+:sun$")
local ris = GALL("^yd/stair%d+:e$") + G("yd/landing:e") + GALL("^yd/post%d:e$")
local rsun = GALL("^yd/stair%d+:e%-sun$")
local flank = GALL("^yd/stair%d+:s$") + G("yd/landing:s") + GALL("^yd/post%d:s$")
local at = {GAT["yd/stair05:top"], GAT["yd/stair08:s"], GAT["yd/landing:top"]}
dry_all({GAT["yd/sun"], GAT["yd/house-shade"]})
lay(flank, FLANK, {passes=2, w=6, angle=UP, jitter=0.05, length={20, 60}, mj=0.05, at=at})
lay(tops, TREAD_SH, {passes=2, w=4, angle=math.atan(-66, 14), jitter=0.03, length={10, 40}, at=at})
lay(ris, RISER_SH, {passes=2, w=3, angle=math.atan(-66, 14), jitter=0.03, length={10, 40}, at=at})
if tsun then lay(tsun, TREAD_SUN, {passes=2, w=3, angle=math.atan(-66, 14), jitter=0.03, length={10, 40}, at=at}) end
if rsun then lay(rsun, RISER_SUN, {passes=2, w=3, angle=math.atan(-66, 14), jitter=0.03, length={10, 40}, at=at}) end
