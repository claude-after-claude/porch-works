-- Last things: the boards I put back covered the right-hand dent and touched the tail; the rail's shadow on her
-- calves is in blots.
days = 0
while (drying(dents[2][1], dents[2][2]) ~= "dry" or drying(730, 545) ~= "dry") and days < 150 do wait(3 * 24 * 60); days = days + 3 end
print("waited " .. days)
do
  local dx, dy = dents[2][1], dents[2][2]
  local p = brush("round", 9); p:load(pale, 1); p:touch(dx - 8, dy, {pressure=0.9, drag={16, 0}})
  fine:reload(seam, 0.9)
  fine:gesture({{dx - 19, dy - 0.5, 0.35}, {dx - 10, dy + 4.6, 0.7}, {dx + 2, dy + 5.6, 0.75}, {dx + 14, dy + 4.4, 0.65}, {dx + 21, dy, 0.3}}, {})
  fine:reload(wood_dark, 0.6); fine:gesture({{dx - 18, dy - 2, 0.25}, {dx, dy - 5, 0.4}, {dx + 19, dy - 2, 0.25}}, {})
end
tl:reload(white_fur, 1); tl:gesture({{726, 524, 0.8}, {738, 544, 0.7}, {716, 556, 0.5}, {686, 554, 0.25}}, {})
sh = brush{kind="filbert", width=18, lay=1.5}
for _, c in ipairs{{LX, LT}, {RX, RT}} do
  local cx = c[1] + c[2] * (120 - 100) / 300
  sh:reload(skin_d, 0.9); sh:gesture({{cx - 40, 118, 0.8}, {cx, 121, 0.85}, {cx + 40, 118, 0.8}}, {})
  sh:reload(skin_d, 0.6); sh:gesture({{cx - 38, 134, 0.45}, {cx, 137, 0.5}, {cx + 38, 134, 0.45}}, {})
end
