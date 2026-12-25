-- THE SKIN: the cap and the base. Red and taut on the left, lit from the upper left; brown, dull and shrivelled on
-- the right, where its dark side is lost in the wall.
RED_L = pile{{"vermilion", 2.4}, {"yellow ochre", 0.5}, {"lead white", 0.25}, name="skin, lit"}             -- 180,57,47
RED_M = pile{{"vermilion", 2}, {"burnt sienna", 0.8}, {"bone black", 0.35}, name="skin"}                     -- 135,49,39
RED_D = pile{{"vermilion", 0.8}, {"raw umber", 0.9}, {"bone black", 1.6}, name="skin, dark"}                 -- about 65,38,33
ROT_L = pile{{"burnt sienna", 2}, {"yellow ochre", 1}, {"raw umber", 0.3}, {"bone black", 0.15}, name="gone, lit"}   -- 142,102,77
ROT_M = pile{{"burnt sienna", 2}, {"raw umber", 0.6}, {"bone black", 0.45}, name="gone"}                    -- 82,61,52
ROT_D = pile{{"raw umber", 1.2}, {"bone black", 1.6}, {"burnt sienna", 0.5}, name="gone, dark"}              -- 49,41,36
SKINM = CAPM + BASEM
local function sw(k, rot) return function(x, y)
    local a = {W3(SKIN_T(x, y))}; local r = ROT(x, y); r = smooth((r - 0.25) / 0.55)
    return math.max(0.004, a[k] * (rot and r or (1 - r))) end end
SKIN_PILES = {{RED_D, sw(1)}, {RED_M, sw(2)}, {RED_L, sw(3)}, {ROT_D, sw(1, true)}, {ROT_M, sw(2, true)}, {ROT_L, sw(3, true)}}
SKIN_AT = {PT(-120, 190), PT(160, 170), PT(-120, -215), PT(150, -205), PT(0, 150)}
-- strokes run down the fruit's meridians
lay(SKINM, RED_M, {w=9, angle=UP + LEAN, jitter=0.35, mj=0.07, length={20, 70}, cov=2.8, piles=SKIN_PILES})
dry_all(SKIN_AT)
lay(SKINM, RED_M, {w=7, angle=UP + LEAN, jitter=0.3, mj=0.07, length={14, 50}, cov=2.6, piles=SKIN_PILES})
dry_all(SKIN_AT)
