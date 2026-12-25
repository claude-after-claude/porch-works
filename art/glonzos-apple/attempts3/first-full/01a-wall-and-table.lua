-- THE WALL AND THE TABLE. A dark warm wall, a little lighter low on the left; the table's far edge is found on the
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
-- the table: the fruit's shadow lies to the right of it and a little toward me, soft at its far end
local TABM = rect(0, TABLE_Y, 1000, H - TABLE_Y) * NOFRUIT
local bx, by = TOCANVAS(70, -252)
function CAST(x, y)
  local dx, dy = (x - bx - 200) / 470, (y - by - 6) / (46 + 0.05 * math.max(0, x - bx))
  local e = 1 - (dx * dx + dy * dy)
  local under = clamp(1 - ((x - bx + 60) / 250) ^ 2 - ((y - by + 4) / 26) ^ 2, 0, 1)     -- right under the fruit it is darkest
  return clamp(math.max(smooth(e / 0.55) * (1 - 0.35 * smooth((x - 760) / 240)), under * 1.2), 0, 1)
end
local function tt(x, y) return clamp(0.62 + 0.38 * smooth((520 - x) / 500) - 0.25 * smooth((x - 600) / 400) - 0.2 * smooth((TABLE_Y + 70 - y) / 70) * smooth((x - 500) / 300), 0, 1) end
local tp = {{TAB_SH, function(x, y) return math.max(0.004, CAST(x, y)) end},
            {TAB_M, function(x, y) local t = tt(x, y); return math.max(0.004, (1 - CAST(x, y)) * (1 - t)) end},
            {TAB_L, function(x, y) local t = tt(x, y); return math.max(0.004, (1 - CAST(x, y)) * t) end}}
lay(TABM, TAB_M, {w=14, angle=0.02, jitter=0.12, mj=0.04, length={40, 130}, cov=2.8, piles=tp})
dry_all{{120, 980}, {880, 1000}, {700, 900}}
lay(TABM, TAB_M, {w=10, angle=0.02, jitter=0.15, mj=0.03, length={10, 30}, cov=3, piles=tp})
dry_all{{120, 980}, {880, 1000}, {700, 900}}
