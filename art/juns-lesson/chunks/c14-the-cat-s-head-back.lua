-- The dark I put back behind the legs ran down over the cat's head and back: a lost edge loses its way downward too.
-- When it is dry: the top of the cat again, its head, ears and face, by the same hand as before. And the pedals.
days = 0
while (drying(395, 452) ~= "dry" or drying(520, 452) ~= "dry" or drying(610, 450) ~= "dry") and days < 150 do wait(3 * 24 * 60); days = days + 3 end
print("waited " .. days)
row(18, white_fur, 0.85); row(9, white_fur, 0.9); row(0, white_fur, 0.9)
for _, p in ipairs{{606, 478}, {592, 486}, {622, 484}, {640, 470}, {648, 482}} do hb:reload(white_fur, 1); hb:touch(p[1], p[2], {pressure=0.9}) end
for _, p in ipairs{{399, 470}, {386, 482}, {392, 476}, {404, 486}, {380, 489}, {410, 476}, {376, 478}} do hh:reload(white_fur, 1); hh:touch(p[1], p[2], {pressure=0.9}) end
hh:reload(grey_fur, 0.7); hh:touch(410, 494, {pressure=0.5}); hh:touch(398, 500, {pressure=0.45})
work(poly({{373, 460}, {388, 428}, {403, 456}}), {hand="detail", pile=white_fur, coverage=3, fill=true, clip=true})
work(poly({{365, 487}, {340, 461}, {368, 462}}), {hand="detail", pile=white_fur, coverage=3, fill=true, clip=true})
work(poly({{380, 457}, {388, 438}, {396, 455}}), {hand="detail", pile=pink, coverage=2, fill=true, clip=true})
work(poly({{363, 480}, {348, 465}, {364, 466}}), {hand="detail", pile=pink, coverage=2, fill=true, clip=true})
dk:reload(shadow_line, 0.8); dk:gesture({{427, 468, 0.3}, {424, 486, 0.5}, {430, 500, 0.3}}, {})
dk:reload(shadow_line, 0.9); dk:gesture({{584, 462, 0.15}, {572, 476, 0.4}, {568, 492, 0.55}, {580, 506, 0.5}, {606, 512, 0.4}}, {})
for _, X in ipairs{-10.5, 2.5} do
  local px = sx(X, 104)
  local pb = brush("round", 13); pb:load(brass_d, 1); pb:stroke({{px, GAP - 8}, {px + 0.5, GAP + 4}}, {pressure={0.6, 0.9}})
  local pl = brush("round", 9); pl:load(brass, 1); pl:stroke({{px - 1, GAP - 6}, {px - 1, GAP + 3}}, {pressure={0.5, 0.9}})
end
wait(5 * 24 * 60)
work(poly({{391, 466}, {398, 461}, {406, 463}, {408, 469}, {401, 473}, {393, 471}}, true), {hand="detail", pile=iris, coverage=3, fill=true, clip=true})
pen:reload(ink_c, 0.7); pen:gesture({{373, 480, 0.3}, {379, 485, 0.5}, {387, 484, 0.3}}, {})
pen:reload(pink, 0.9); pen:touch(398, 485, {pressure=0.8}); pen:touch(399.5, 486, {pressure=0.7})
pen:reload(ink_c, 0.6); pen:gesture({{399, 488, 0.3}, {401, 492, 0.35}, {397, 495, 0.3}}, {}); pen:gesture({{401, 492, 0.3}, {406, 493, 0.3}}, {})
for _, w in ipairs{{{404, 490}, {424, 484}}, {{405, 493}, {426, 494}}, {{392, 493}, {380, 506}}, {{395, 495}, {388, 510}}} do
  wh:reload(grey_fur, 0.6); wh:gesture({{w[1][1], w[1][2], 0.4}, {w[2][1], w[2][2], 0.1}}, {})
end
wait(5 * 24 * 60)
pen:reload(ink_c, 0.9); pen:gesture({{402.5, 462.5, 0.5}, {403.5, 466.5, 0.85}, {404, 471, 0.5}}, {})
pen:reload(ink_c, 0.8); pen:gesture({{390, 466, 0.3}, {397, 460.5, 0.5}, {406, 461.5, 0.5}, {409.5, 468, 0.3}}, {})
pen:reload(glint, 0.9); pen:touch(400.5, 464, {pressure=0.45})
