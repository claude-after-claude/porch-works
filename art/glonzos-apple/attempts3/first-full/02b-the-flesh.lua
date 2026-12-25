-- THE FLESH, which is the bone: the one large light. Pale and a little green where it is fresh, a cool half-tone in
-- the cap's shadow and in the pits of the bites, tan and then brown toward the right.
palette{scrape={BG_D, BG_M, BG_W, TAB_L, TAB_M, TAB_SH}}
FL_L = pile{{"lead white", 10}, {"Naples yellow", 0.6}, {"viridian", 0.03}, name="flesh, lit"}                                  -- 225,217,164
FL_M = pile{{"lead white", 6}, {"Naples yellow", 0.6}, {"yellow ochre", 0.4}, {"raw umber", 0.4}, {"viridian", 0.05}, name="flesh"}   -- 212,190,134
FL_H = pile{{"lead white", 3}, {"yellow ochre", 0.6}, {"raw umber", 0.9}, {"cobalt blue", 0.12}, {"bone black", 0.15}, name="flesh, half-tone"}   -- 150,132,122
FL_SH = pile{{"lead white", 2}, {"yellow ochre", 0.8}, {"raw umber", 1.3}, {"bone black", 0.3}, {"cobalt blue", 0.08}, name="flesh, shadow"}      -- 138,116,102
FL_BR = pile{{"lead white", 1.2}, {"yellow ochre", 1.6}, {"burnt sienna", 0.9}, {"raw umber", 0.9}, name="flesh, browned"}      -- 193,145,96
FL_BRD = pile{{"yellow ochre", 1}, {"burnt sienna", 1.2}, {"raw umber", 1.4}, {"bone black", 0.4}, name="flesh, brown"}          -- 128,95,73
local function fw(k) return function(x, y)
    local t = FLESH_T(x, y); local b = FLESH_B(x, y); local f = 1 - b; local v
    if k == 1 then v = f * clamp((t - 0.52) / 0.3, 0, 1)
    elseif k == 2 then v = f * math.max(0, 1 - math.abs(t - 0.52) / 0.3)
    elseif k == 3 then v = f * clamp((0.52 - t) / 0.3, 0, 1) * (1 - 0.6 * clamp((0.25 - t) / 0.25, 0, 1))
    elseif k == 4 then v = f * clamp((0.25 - t) / 0.25, 0, 1) * 0.8
    elseif k == 5 then v = b * clamp((t - 0.2) / 0.4, 0, 1)
    else v = b * clamp(1 - (t - 0.2) / 0.4, 0, 1) end
    return math.max(0.004, v) end end
FLESH_PILES = {{FL_L, fw(1)}, {FL_M, fw(2)}, {FL_H, fw(3)}, {FL_SH, fw(4)}, {FL_BR, fw(5)}, {FL_BRD, fw(6)}}
FLESH_AT = {PT(-170, -40), PT(0, -30), PT(140, -40), PT(-150, 60), PT(150, 50)}
local FM = FLESHM - HOLES:shrink(3)
lay(FM, FL_M, {w=7, angle=0.5, jitter=1.2, mj=0.05, length={8, 24}, cov=3, piles=FLESH_PILES})
dry_all(FLESH_AT)
lay(FM, FL_M, {w=6, angle=-0.3, jitter=1.2, mj=0.05, length={7, 20}, cov=3, piles=FLESH_PILES})
dry_all(FLESH_AT)
