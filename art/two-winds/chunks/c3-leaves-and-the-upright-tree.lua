-- Left tree's leaves: flat pads lying along the branches, each touch dragged downwind.
dab = brush("filbert", 7)
function leaves(b, pile_, spots, n, sx, sy, len)
  for _, s in ipairs(spots) do
    for k = 1, n do
      if k % 4 == 1 then b:reload(pile_, 0.8) end
      local l = len * rand(0.6, 1.3)
      b:touch(s[1] + randn(0, sx), s[2] + randn(0, sy), {pressure=rand(0.35, 0.7), drag={l, rand(-0.12, 0.12) * l}, angle=0})
    end
  end
end
leaves(dab, leaf_d, tips, 5, 13, 4, 10)
light = {}
for i, t in ipairs(tips) do if i % 2 == 0 then light[#light + 1] = {t[1] - 4, t[2] - 5} end end
leaves(dab, leaf_l, light, 3, 11, 3, 9)

-- Right: the trunk upright, the branches as they grew, to both sides alike.
RX = 690
grow(limb, {{RX, 420, 1}, {RX + 1, 380, 1}, {RX - 1, 330, 0.85}, {RX + 1, 280, 0.7}, {RX, 235, 0.5}, {RX + 1, 195, 0.3}, {RX, 160, 0}}, 2)
grow(limb, {{RX - 5, 421, 0.9}, {RX - 3, 395, 0.7}, {RX - 1, 365, 0}}, 1)
grow(limb, {{RX + 5, 421, 0.9}, {RX + 3, 395, 0.7}, {RX + 1, 365, 0}}, 1)
straight = {}
for _, b in ipairs{{338, 62, 58, 0.55}, {296, 54, 70, 0.5}, {256, 42, 72, 0.42}, {222, 26, 60, 0.32}} do   -- {height, out, up, weight}
  for _, side in ipairs{-1, 1} do
    local y, out, up, p = b[1] + (side < 0 and 6 or 0), b[2], b[3], b[4]
    straight[#straight + 1] = {side, {{RX, y, p}, {RX + side * out * 0.4, y - up * 0.5, p * 0.8}, {RX + side * out * 0.8, y - up * 0.85, p * 0.5},
                                      {RX + side * out * 1.25, y - up * 1.15, 0}}}
  end
end
tips_lee, tips_wind = {}, {}
for _, s in ipairs(straight) do
  local side, pts = s[1], s[2]
  grow(limb, pts)
  for k = 2, 3 do                                   -- twigs fork to both sides of each branch, unbent
    local x, y = pts[k][1], pts[k][2]
    for _, f in ipairs{-1, 1} do
      local t = {{x, y, 0.45}, {x + f * 14 + side * 6, y - 16, 0.3}, {x + f * 24 + side * 12, y - 34, 0}}
      grow(twig, t, 2)
      local into = (side > 0) and tips_lee or tips_wind
      into[#into + 1] = {t[3][1], t[3][2]}; into[#into + 1] = {t[2][1], t[2][2]}
    end
  end
  local into = (side > 0) and tips_lee or tips_wind
  into[#into + 1] = {pts[4][1], pts[4][2]}
end
tips_lee[#tips_lee + 1] = {RX + 8, 172}
-- nearly all the leaves on the lee side, pulled out from their twigs
for _, t in ipairs(tips_lee) do t[1] = t[1] + 9 end
leaves(dab, leaf_d, tips_lee, 6, 9, 7, 12)
lee_light = {}
for i, t in ipairs(tips_lee) do if i % 2 == 0 then lee_light[#lee_light + 1] = {t[1] + 4, t[2] - 5} end end
leaves(dab, leaf_l, lee_light, 3, 9, 6, 10)
-- a handful still holding on to windward
leaves(dab, leaf_d, {tips_wind[2], tips_wind[7], tips_wind[11], tips_wind[16]}, 1, 2, 2, 9)
-- and loose ones: three crossing the bare side, the rest going off downwind
small = brush("filbert", 5)
for i, q in ipairs{{560, 250, 0.3}, {612, 196, -0.5}, {640, 300, 0.7}, {806, 232, 0.4}, {828, 290, -0.6}, {850, 196, 0.9}, {874, 262, 0.2},
                   {896, 330, -0.3}, {918, 228, 1.1}, {940, 300, 0.5}, {956, 250, -0.8}, {800, 340, 0.9}} do
  small:reload(i % 3 == 0 and leaf_l or leaf_d, 0.7)
  small:touch(q[1], q[2], {pressure=0.5, drag={7 * math.cos(q[3]), 7 * math.sin(q[3])}, angle=q[3]})
end
-- a little dark in the grass at each foot
for _, x in ipairs{150, RX} do
  dab:reload(grass_d, 0.8)
  for k = 1, 9 do dab:touch(x + rand(-12, 26), 420 + rand(-3, 5), {pressure=0.5, drag={8, -5}, angle=-0.55}) end
end
