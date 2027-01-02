-- Jun's legs again, a hand's width to the right of where they were so the feet hang over the cat's shoulder and
-- rump and leave its face alone. From behind: the calf, the narrow place above the heel, the ankle bones, the heel,
-- and below it the sole, because a dangling foot points its toes down and shows its sole to whoever is behind it.
LX, RX = 470, 642
prof = {{60, 41}, {100, 40}, {180, 36}, {260, 28}, {330, 22}, {372, 24}, {400, 29}, {428, 27}}
function half(y)
  if y <= prof[1][1] then return prof[1][2] end
  for i = 2, #prof do
    if y <= prof[i][1] then local a, b = prof[i - 1], prof[i]; return a[2] + (b[2] - a[2]) * (y - a[1]) / (b[1] - a[1]) end
  end
  return prof[#prof][2]
end
col_b = brush{kind="filbert", width=16, lay=2.5}
function column(cx, tilt, t, p, y0, y1, press)
  local pts = {}
  local y = y0
  while y < y1 do pts[#pts + 1] = {cx + tilt * (y - 100) / 300 + t * half(y), y, press}; y = y + 28 end
  pts[#pts + 1] = {cx + tilt * (y1 - 100) / 300 + t * half(y1), y1, press}
  col_b:reload(p, 1); col_b:gesture(pts, {wobble=0.4})
end
skin_cols = {{0.78, skin_d}, {0.52, skin_d}, {0.26, skin_m}, {0, skin_m}, {-0.26, skin_l}, {-0.52, skin_l}, {-0.78, skin_l}}
sock_cols = {{0.78, sock_d}, {0.52, sock_d}, {0.26, sock_d}, {0, sock_l}, {-0.26, sock_l}, {-0.52, sock_l}, {-0.78, sock_l}}
LT, RT = -14, 6
for _, c in ipairs(skin_cols) do column(LX, LT, c[1], c[2], 70, 356, 0.9) end
for _, c in ipairs(skin_cols) do column(RX, RT, c[1], c[2], 70, 222, 0.9) end
for _, c in ipairs(sock_cols) do column(RX, RT, c[1], c[2], 214, 426, 0.9) end
for _, c in ipairs(sock_cols) do column(LX, LT, c[1], c[2], 384, 426, 0.9) end
-- the soles, hanging below the heels, in the sock's shadow colour and a little grubby
sole = pile{{"lead white", 2}, {"raw umber", 0.75}, {"cobalt blue", 0.22}, {"yellow ochre", 0.2}, name="sole"}
sole_l = pile{{"lead white", 3}, {"raw umber", 0.4}, {"yellow ochre", 0.2}, name="sole_l"}
function foot(cx, tilt, turn)
  local hx = cx + tilt * (425 - 100) / 300
  local w = {{424, 23}, {448, 19}, {470, 23}, {486, 19}, {495, 11}}
  for _, t in ipairs{0.6, 0, -0.6} do
    local pts = {}
    for _, s in ipairs(w) do pts[#pts + 1] = {hx + turn * (s[1] - 424) * 0.22 + t * s[2], s[1], 0.9} end
    col_b:reload((t < 0) and sole_l or sole, 1); col_b:gesture(pts, {})
  end
  dk:reload(shadow_line, 0.9)
  dk:gesture({{hx - 25, 420, 0.3}, {hx - 10, 430, 0.6}, {hx + 10, 430, 0.6}, {hx + 26, 419, 0.3}}, {})      -- under the heel
end
foot(LX, LT, -1); foot(RX, RT, 0.6)
-- the right sock's top, turned over once
cuff = brush{kind="filbert", width=14, lay=2.5}
local rx0 = RX + RT * (218 - 100) / 300
cuff:load(sock_l, 1); cuff:gesture({{rx0 - half(218) - 3, 216, 0.85}, {rx0 - 8, 222, 0.9}, {rx0 + 12, 222, 0.9}}, {})
cuff:reload(sock_d, 1); cuff:gesture({{rx0 + 8, 222, 0.9}, {rx0 + half(218) + 3, 216, 0.8}}, {})
dk:reload(shadow_line, 0.7); dk:gesture({{rx0 - half(232) - 2, 231, 0.3}, {rx0, 236, 0.45}, {rx0 + half(232) + 2, 230, 0.3}}, {})
-- the left sock, slipped: three rolls of it round the ankle, wider than the ankle is
local function lx_at(y) return LX + LT * (y - 100) / 300 end
for i, y in ipairs{352, 366, 380} do
  local w = half(y) + 6 + i * 1.5
  cuff:reload(sock_l, 1); cuff:gesture({{lx_at(y) - w, y - 3, 0.7}, {lx_at(y) - w * 0.3, y + 4, 0.9}, {lx_at(y) + w * 0.3, y + 4, 0.9}}, {})
  cuff:reload(sock_d, 1); cuff:gesture({{lx_at(y) + w * 0.25, y + 4, 0.9}, {lx_at(y) + w, y - 3, 0.7}}, {})
  dk:reload(shadow_line, 0.7); dk:gesture({{lx_at(y) - w, y + 5, 0.25}, {lx_at(y), y + 11, 0.4}, {lx_at(y) + w, y + 5, 0.25}}, {})
end
