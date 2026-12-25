-- The neck (the head sat apart from the body), the ears, the lines that separate one white thing from another,
-- and when the white is dry the face: one green eye open and looking up at the left foot, the other shut.
hh:reload(white_fur, 1); hh:touch(422, 480 + DY, {pressure=0.9}); hh:reload(white_fur, 1); hh:touch(420, 492 + DY, {pressure=0.85})
function T(pts) local o = {}; for i, p in ipairs(pts) do o[i] = {p[1], p[2] + DY} end; return o end
work(poly(T{{373, 460}, {388, 428}, {403, 456}}), {hand="detail", pile=white_fur, coverage=3, fill=true, clip=true})
work(poly(T{{365, 487}, {340, 461}, {368, 462}}), {hand="detail", pile=white_fur, coverage=3, fill=true, clip=true})
work(poly(T{{380, 457}, {388, 438}, {396, 455}}), {hand="detail", pile=pink, coverage=2, fill=true, clip=true})
work(poly(T{{363, 480}, {348, 465}, {364, 466}}), {hand="detail", pile=pink, coverage=2, fill=true, clip=true})
dk = brush{kind="rigger", width=3, point=1}
dk:load(shadow_line, 0.8)
dk:gesture(P{{408, 502, 0.3}, {420, 509, 0.6}, {436, 507, 0.4}}, {})                                                -- under the chin
dk:reload(shadow_line, 0.8); dk:gesture(P{{427, 468, 0.3}, {424, 486, 0.5}, {430, 500, 0.3}}, {})                    -- behind the jaw
dk:reload(shadow_line, 0.8); dk:gesture(P{{436, 521, 0.3}, {450, 512, 0.4}}, {})                                     -- between the front legs
dk:reload(shadow_line, 0.9); dk:gesture(P{{584, 462, 0.15}, {572, 476, 0.4}, {568, 492, 0.55}, {580, 506, 0.5}, {606, 512, 0.4}}, {})   -- the haunch
dk:reload(shadow_line, 0.9); dk:gesture(P{{600, 500, 0.3}, {578, 514, 0.5}, {556, 522, 0.4}}, {})                    -- the hind foot
dk:reload(shadow_line, 0.8); dk:gesture(P{{660, 498, 0.3}, {690, 514, 0.45}, {722, 532, 0.45}, {730, 546, 0.3}}, {})  -- under the tail
days = 0
while (drying(392, 478 + DY) ~= "dry" or drying(400, 466 + DY) ~= "dry") and days < 150 do wait(3 * 24 * 60); days = days + 3 end
print("waited " .. days)
iris = pile{{"emerald green", 2}, {"lemon chrome", 0.9}, {"lead white", 0.5}, name="iris"}
ink_c = pile{{"bone black", 1}, {"raw umber", 0.3}, medium=0.3, name="ink_c"}
pen = brush{kind="rigger", width=2, point=1}
work(poly(T{{391, 466}, {398, 461}, {406, 463}, {408, 469}, {401, 473}, {393, 471}}, true), {hand="detail", pile=iris, coverage=3, fill=true, clip=true})
pen:load(ink_c, 0.7); pen:gesture(P{{373, 480, 0.3}, {379, 485, 0.5}, {387, 484, 0.3}}, {})                          -- the other eye, shut
pen:reload(pink, 0.9); pen:touch(398, 485 + DY, {pressure=0.8}); pen:touch(399.5, 486 + DY, {pressure=0.7})          -- nose
pen:reload(ink_c, 0.6); pen:gesture(P{{399, 488, 0.3}, {401, 492, 0.35}, {397, 495, 0.3}}, {}); pen:gesture(P{{401, 492, 0.3}, {406, 493, 0.3}}, {})
wh = brush{kind="rigger", width=1.2, point=1}
for _, w in ipairs{{{404, 490}, {424, 484}}, {{405, 493}, {426, 494}}, {{392, 493}, {380, 506}}, {{395, 495}, {388, 510}}} do
  wh:reload(grey_fur, 0.6); wh:gesture(P{{w[1][1], w[1][2], 0.4}, {w[2][1], w[2][2], 0.1}}, {})
end
wait(5 * 24 * 60)
-- the pupil a slit set toward the upper right, where the foot will hang; the lid; the glint
pen:reload(ink_c, 0.9); pen:gesture(P{{403.5, 462.5, 0.5}, {404.5, 466.5, 0.85}, {405, 471, 0.5}}, {})
pen:reload(ink_c, 0.8); pen:gesture(P{{390, 466, 0.3}, {397, 460.5, 0.5}, {406, 461.5, 0.5}, {409.5, 468, 0.3}}, {})
pen:reload(glint, 0.9); pen:touch(401.5, 464 + DY, {pressure=0.45})
