-- THE TABLE: lit on the left and near me, duller to the right and at its far edge.
-- the table: the fruit's shadow lies to the right of it and a little toward me, soft at its far end
TABM = rect(0, TABLE_Y, 1000, H - TABLE_Y) * NOFRUIT
CBX, CBY = TOCANVAS(70, -252)
local bx, by = CBX, CBY
function CAST(x, y)
  local dx, dy = (x - bx - 200) / 470, (y - by - 6) / (46 + 0.05 * math.max(0, x - bx))
  local e = 1 - (dx * dx + dy * dy)
  local under = clamp(1 - ((x - bx + 60) / 250) ^ 2 - ((y - by + 4) / 26) ^ 2, 0, 1)     -- right under the fruit it is darkest
  return clamp(math.max(smooth(e / 0.55) * (1 - 0.35 * smooth((x - 760) / 240)), under * 1.2), 0, 1)
end
local function tt(x, y) return clamp(0.62 + 0.38 * smooth((520 - x) / 500) - 0.25 * smooth((x - 600) / 400) - 0.2 * smooth((TABLE_Y + 70 - y) / 70) * smooth((x - 500) / 300), 0, 1) end
local tp = {{TAB_M, function(x, y) return math.max(0.004, 1 - tt(x, y)) end}, {TAB_L, function(x, y) return math.max(0.004, tt(x, y)) end}}
lay(TABM, TAB_M, {w=14, angle=0.02, jitter=0.12, mj=0.04, length={40, 130}, cov=2.8, piles=tp})
dry_all{{120, 980}, {880, 1000}, {700, 900}}
lay(TABM, TAB_M, {w=10, angle=0.02, jitter=0.15, mj=0.03, length={14, 40}, cov=3, piles=tp})
dry_all{{120, 980}, {880, 1000}, {700, 900}}
