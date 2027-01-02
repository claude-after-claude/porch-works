-- The pupil sank into the wet green. Four days, then the slit again, set toward the upper right: that is where the
-- left heel will hang. Then Jun: two lower legs coming down from behind the bench's front rail, from behind and near.
-- The left sock has slipped (it is the foot she swings; the cat knows), so that calf is bare to the ankle.
wait(4 * 24 * 60)
pen:reload(ink_c, 0.9); pen:gesture({{402.5, 462.5, 0.5}, {403.5, 466.5, 0.85}, {404, 471, 0.5}}, {})
pen:reload(ink_c, 0.8); pen:gesture({{390, 466, 0.3}, {397, 460.5, 0.5}, {406, 461.5, 0.5}, {409.5, 468, 0.3}}, {})
pen:reload(glint, 0.9); pen:touch(400.5, 464, {pressure=0.45})

skin_l = pile{{"lead white", 3}, {"yellow ochre", 0.8}, {"vermilion", 0.25}, name="skin_l"}
skin_m = pile{{"lead white", 2}, {"yellow ochre", 0.9}, {"vermilion", 0.35}, {"raw umber", 0.3}, name="skin_m"}
skin_d = pile{{"raw sienna", 1.4}, {"vermilion", 0.3}, {"raw umber", 0.9}, {"lead white", 0.8}, {"cobalt blue", 0.15}, name="skin_d"}
sock_l = pile{{"lead white", 4}, {"yellow ochre", 0.12}, name="sock_l"}
sock_d = pile{{"lead white", 2.2}, {"cobalt blue", 0.3}, {"raw umber", 0.5}, name="sock_d"}
LX, RX = 432, 618
function half(y)             -- half the leg's width going down: calf, ankle, heel
  if y < 150 then return 44 - (150 - y) * 0.02 elseif y < 385 then return 44 - (y - 150) / 235 * 17 else return 27 + (y - 385) / 35 * 5 end
end
leg_b = brush{kind="filbert", width=26, lay=3}
function column(cx, t, p, y0, y1, press)
  local pts = {}
  for y = y0, y1, 45 do pts[#pts + 1] = {cx + t * half(y), y, press} end
  pts[#pts + 1] = {cx + t * half(y1), y1, press}
  leg_b:reload(p, 1); leg_b:gesture(pts, {wobble=0.6})
end
function leg(cx, sock_top)
  local skin_end = sock_top or 392
  for _, c in ipairs{{0.7, skin_d}, {0.32, skin_m}, {-0.1, skin_m}, {-0.45, skin_l}, {-0.72, skin_l}} do column(cx, c[1], c[2], 80, skin_end, 0.9) end
end
leg(LX, nil)
leg(RX, 215)
-- the right sock, pulled up: white from below the calf down
for _, c in ipairs{{0.7, sock_d}, {0.3, sock_d}, {-0.1, sock_l}, {-0.45, sock_l}, {-0.72, sock_l}} do column(RX, c[1], c[2], 208, 395, 0.9) end
-- heels: round, lower than the ankle, the sock on both
heel = brush{kind="round", width=34, lay=3}
for _, cx in ipairs{LX, RX} do
  heel:reload(sock_d, 1); heel:touch(cx + 9, 418, {pressure=0.95})
  heel:reload(sock_l, 1); heel:touch(cx - 7, 414, {pressure=0.95}); heel:reload(sock_l, 1); heel:touch(cx - 2, 426, {pressure=0.9})
end
-- the left sock, slipped: rolls of it round the ankle
roll = brush{kind="filbert", width=15, lay=3}
for i, y in ipairs{366, 380, 394} do
  local w = half(y) + 5 + i
  roll:reload(sock_l, 1); roll:gesture({{LX - w, y - 2, 0.7}, {LX - w * 0.3, y + 4, 0.9}, {LX + w * 0.35, y + 3, 0.9}}, {})
  roll:reload(sock_d, 1); roll:gesture({{LX + w * 0.3, y + 3, 0.85}, {LX + w, y - 3, 0.7}}, {})
end
