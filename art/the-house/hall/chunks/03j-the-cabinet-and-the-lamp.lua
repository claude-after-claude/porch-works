-- BY THE FRONT DOOR: a small table and on it THE LAMP nobody put out; and nuntiator's CABINET, tall and narrow. Its
-- glass doors face the hall, so from here they are a sliver with the cups in it; its side is toward the lamp and
-- takes the light.
TABLE_T = pile{{"yellow ochre", 2.5}, {"raw umber", 0.9}, {"burnt sienna", 0.5}, {"lead white", 1.6}, name="the table's top, in the lamp"}
CAB_LIT = pile{{"lead white", 3.2}, {"yellow ochre", 2.2}, {"burnt sienna", 0.6}, {"raw umber", 0.7}, name="the cabinet's side, lit"}
GLASS = pile{{"bone black", 2}, {"raw umber", 1.2}, {"viridian", 0.25}, {"lead white", 0.5}, name="the cabinet's glass, edge-on"}
lay(G("hall/table:top"), TABLE_T, {passes=2, w=5, angle=BOARD, length={20, 60}, at={GAT["hall/table:top"]}})
lay(G("hall/table:e", "hall/table:s", "hall/table-leg*"), CAB_F, {passes=2, w=4, angle=math.pi / 2, length={20, 60}, at={GAT["hall/table:e"]}})
lay(G("hall/cabinet:top"), CAB_F, {passes=2, w=5, angle=BOARD, length={20, 60}, piles={{CAB_F, 1}, {TABLE_T, 0.5}}, at={GAT["hall/cabinet:top"]}})
lay(G("hall/cabinet:s"), CAB_LIT, {passes=2, w=6, angle=math.pi / 2, jitter=0.04, length={40, 110}, mj=0.08,
  piles={{CAB_LIT, function(x, y) local X, Z = FAR(x, y, 0.94); return clamp(1.15 - math.abs(Z - 1.15) / 1.3, 0.15, 1) end}, {CAB_F, function(x, y) local X, Z = FAR(x, y, 0.94); return clamp(math.abs(Z - 1.15) / 1.3 - 0.1, 0, 1) end}},
  at={GAT["hall/cabinet:s"]}})
lay(G("hall/cabinet:e"), GLASS, {passes=2, w=5, angle=math.pi / 2, length={40, 110}, jitter=0.03, at={GAT["hall/cabinet:e"]}})
-- the cups behind the glass: two rows of pale touches down the sliver
dry_all({GAT["hall/cabinet:e"]})
local cups = nil
for row = 0, 2 do for k = 0, 3 do
  local c = P(5.36, 1.0 + 0.11 * k + 0.02, 0.82 + 0.22 * row)
  local e = ellipse(c[1], c[2], 2.1, 2.6)
  cups = cups and (cups + e) or e
end end
lay(cups * G("hall/cabinet:e"), SHADE, {passes=2, w=2, length={3, 7}, at={P(5.36, 1.2, 1.04)}})
-- the lamp: a round shade on a thin foot, seen from above like everything else, so its open top shows and is the
-- lightest thing in the hall. It goes on over the dry wall, twice.
dry_all({GAT["hall/west"], {60, 300}, {40, 1000}, GAT["hall/table:top"]})
SHADE_T = pile{{"lead white", 10}, {"Naples yellow", 0.9}, {"yellow ochre", 0.15}, name="the lamp, looking into it"}
local function ring(X, Y, Z, r, n) local t = {}; for i = 0, n - 1 do local a = 2 * math.pi * i / n; t[#t + 1] = P(X + r * math.cos(a), Y + r * math.sin(a), Z) end; return t end
local function ext(t) local l, r = t[1], t[1]; for _, q in ipairs(t) do if q[1] < l[1] then l = q end; if q[1] > r[1] then r = q end end; return l, r end
local LX, LY = 5.22, 0.5
local bot, top = ring(LX, LY, 1.04, 0.2, 28), ring(LX, LY, 1.37, 0.115, 28)
local bl, br = ext(bot); local tl, tr = ext(top)
lamp_top = poly(top)
lamp_shade = (poly(bot) + poly{bl, br, tr, tl}) - lamp_top
local f0, f1 = P(LX, LY, 0.72), P(LX, LY, 1.02)
lay(ribbon({f0, f1}, 3.2) + poly(ring(LX, LY, 0.725, 0.075, 16)), GAP, {passes=2, w=3, angle=math.pi / 2, length={8, 20}, at={f0}})
lay(lamp_shade, SHADE, {passes=2, w=5, angle=math.pi / 2, length={14, 40}, jitter=0.05, at={P(LX, LY, 1.2)}})
lay(lamp_top, SHADE_T, {passes=2, w=4, angle=0, length={10, 30}, at={P(LX, LY, 1.37)}})
