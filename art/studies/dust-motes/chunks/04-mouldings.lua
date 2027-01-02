-- The joinery. None of it is a drawn line: a moulding is a soft dark beside a soft light, and which side the dark is
-- on says where the window is. The hand wobbles, the pressure changes along the way, and corners are not closed.
local days = 0
while (drying(120, 400) ~= "dry" or drying(750, 500) ~= "dry" or drying(750, 150) ~= "dry") and days < 400 do wait(2 * 24 * 60); days = days + 2 end
palette{scrape={PANE_L, PANE_M, PANE_D, N_DARK, C_MID}}
M_DARK  = pile{{"lead white", 2.8}, {"bone black", 1.3}, {"raw umber", 0.6}, medium=0.3}           -- a shade below the wall
M_LIGHT = pile{{"lead white", 7}, {"bone black", 0.7}, {"raw umber", 0.4}, medium=0.3}             -- a shade above it
BROWN   = pile{{"raw umber", 2.2}, {"burnt sienna", 0.7}, {"bone black", 1.2}, {"lead white", 0.6}}
BLUEBLK = pile{{"bone black", 3}, {"cobalt blue", 0.3}, {"raw umber", 0.6}, {"lead white", 0.2}}
local dk = brush{kind="filbert", width=5}
local lt = brush{kind="filbert", width=4}
local k = 0
local function soft(b, p, pts, pr)                     -- one unruled line, pressed unevenly
  k = k + 1
  local g = {}
  for i, q in ipairs(pts) do g[i] = {q[1], q[2], pr * (0.75 + 0.5 * ((k * 7 + i * 3) % 5) / 4)} end
  b:reload(p, 0.85); b:gesture(g, {wobble=1.0})
end
local function mid(a, b, t) return {a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t} end
local function line(b, p, a, c, pr) soft(b, p, {a, mid(a, c, 0.33), mid(a, c, 0.7), c}, pr) end
-- a sunk panel: the light comes from the window (xw says which side that is), so the edge nearer the window and the
-- top edge hold a shadow, the far edge and the bottom catch a little light
local function panel(x0, y0, x1, y1, window_on_right)
  line(dk, M_DARK, {x0 + 2, y0}, {x1 - 3, y0}, 0.4)
  if window_on_right then line(dk, M_DARK, {x1, y0 + 2}, {x1, y1 - 4}, 0.35); line(lt, M_LIGHT, {x0, y0 + 5}, {x0, y1 - 2}, 0.22)
  else line(dk, M_DARK, {x0, y0 + 2}, {x0, y1 - 4}, 0.35); line(lt, M_LIGHT, {x1, y0 + 5}, {x1, y1 - 2}, 0.22) end
  line(lt, M_LIGHT, {x0 + 4, y1}, {x1 - 2, y1}, 0.25)
end
-- left wall: two tall panels, the dado rail, two low panels, the skirting
panel(14, 158, 76, 578, true); panel(108, 158, 208, 578, true)
line(lt, M_LIGHT, {0, 606}, {244, 607}, 0.3); line(dk, M_DARK, {0, 616}, {244, 617}, 0.4)
panel(14, 642, 76, 792, true); panel(108, 642, 208, 792, true)
line(lt, M_LIGHT, {0, 800}, {244, 800}, 0.2)
-- the box under the window, and its panel
line(dk, M_DARK, {245, 615}, {245, 812}, 0.3); panel(276, 640, 506, 792, false)
line(dk, M_DARK, {544, 612}, {545, 812}, 0.45)
-- the cornice: a light fillet and the shadow under it; on the right it drops lower, with the brown band beneath it
-- and under that the blue-black one that sits on the door frame
line(lt, M_LIGHT, {0, 62}, {560, 63}, 0.3); line(dk, M_DARK, {0, 84}, {562, 85}, 0.55)
work(rect(566, 128, 434, 48), {hand="body", tool="filbert 9", pile=BROWN, coverage=2.2, angle=0, length={40, 100}, fill=true, clip=true})
work(rect(566, 176, 434, 40), {hand="body", tool="filbert 9", pile=BLUEBLK, coverage=2.2, angle=0, length={40, 100}, fill=true, clip=true})
blend(rect(566, 166, 434, 20), {angle=math.pi / 2})
line(lt, M_LIGHT, {566, 108}, {1000, 108}, 0.3); line(dk, M_DARK, {564, 86}, {564, 216}, 0.4)
-- the door: its frame steps in twice, then the leaf, then three panels
line(lt, M_LIGHT, {578, 222}, {578, 808}, 0.3); line(dk, M_DARK, {600, 244}, {600, 806}, 0.3); line(dk, M_DARK, {631, 280}, {631, 806}, 0.5)
line(lt, M_LIGHT, {580, 221}, {930, 221}, 0.32); line(dk, M_DARK, {602, 246}, {908, 246}, 0.3); line(dk, M_DARK, {633, 279}, {870, 279}, 0.5)
line(dk, M_DARK, {872, 280}, {872, 806}, 0.4); line(lt, M_LIGHT, {909, 246}, {909, 806}, 0.2); line(dk, M_DARK, {932, 222}, {932, 808}, 0.4)
panel(686, 316, 822, 397, false); panel(686, 444, 822, 615, false); panel(686, 669, 822, 752, false)
-- the handle
dk:reload(BLUEBLK, 0.7); dk:gesture({{648, 548, 0.3}, {649, 562, 0.5}, {648, 578, 0.3}})
lt:reload(M_LIGHT, 0.8); lt:touch(651, 560, {pressure=0.4})
