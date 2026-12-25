-- It is an animal now, but its ears are two thorns and it stops in a grey stump. Real ears, a round rump, the haunch
-- drawn in, and then, when the white is dry, the face: one green eye open and looking up, the other shut.
work(poly({{373, 460}, {388, 428}, {403, 456}}), {hand="detail", pile=white_fur, coverage=3, fill=true, clip=true})
work(poly({{365, 487}, {340, 461}, {368, 462}}), {hand="detail", pile=white_fur, coverage=3, fill=true, clip=true})
work(poly({{380, 457}, {388, 438}, {396, 455}}), {hand="detail", pile=pink, coverage=2, fill=true, clip=true})
work(poly({{363, 480}, {348, 465}, {364, 466}}), {hand="detail", pile=pink, coverage=2, fill=true, clip=true})
for _, p in ipairs{{646, 478}, {654, 492}, {646, 504}, {636, 468}} do hb:reload(white_fur, 1); hb:touch(p[1], p[2], {pressure=0.9}) end
hb:reload(grey_fur, 0.8); hb:touch(650, 506, {pressure=0.6}); hb:touch(636, 512, {pressure=0.55})
tl:reload(white_fur, 1); tl:gesture({{654, 494, 0.9}, {692, 508, 0.85}, {726, 524, 0.8}, {738, 544, 0.7}, {716, 556, 0.5}, {686, 554, 0.25}}, {})
dk:reload(shadow_line, 0.9); dk:gesture({{584, 462, 0.15}, {572, 476, 0.4}, {568, 492, 0.55}, {580, 506, 0.5}, {606, 512, 0.4}}, {})       -- the haunch
dk:reload(shadow_line, 0.9); dk:gesture({{600, 500, 0.3}, {578, 514, 0.5}, {556, 522, 0.4}}, {})                                              -- the hind foot
dk:reload(shadow_line, 0.8); dk:gesture({{660, 498, 0.3}, {690, 514, 0.45}, {722, 532, 0.45}, {730, 546, 0.3}}, {})                          -- under the tail
wait(4 * 24 * 60)
-- the face. Its up is toward the upper left; the eyes lie on the other diagonal.
iris = pile{{"emerald green", 2}, {"lemon chrome", 0.9}, {"lead white", 0.5}, name="iris"}
pen = brush{kind="rigger", width=2, point=1}
work(poly({{391, 466}, {398, 461}, {406, 463}, {408, 469}, {401, 473}, {393, 471}}, true), {hand="detail", pile=iris, coverage=3, fill=true, clip=true})
pen:load(ink_c or pile{{"bone black", 1}, {"raw umber", 0.3}, medium=0.3, name="ink_c"}, 0.8)
ink_c = ink_c or pile{{"bone black", 1}, {"raw umber", 0.3}, medium=0.3, name="ink_c2"}
pen:gesture({{390, 466, 0.3}, {397, 460, 0.55}, {406, 461, 0.5}, {409, 468, 0.3}}, {})            -- upper lid
pen:reload(ink_c, 0.8); pen:gesture({{401, 463, 0.6}, {403, 467, 0.75}, {404, 471, 0.5}}, {})  -- the pupil, a slit, set toward the heel above
pen:reload(ink_c, 0.7); pen:gesture({{373, 480, 0.3}, {379, 485, 0.5}, {387, 484, 0.3}}, {})  -- the other eye, shut
pen:reload(pink, 0.9); pen:touch(398, 485, {pressure=0.8}); pen:touch(399.5, 486, {pressure=0.7})        -- nose
pen:reload(ink_c, 0.6); pen:gesture({{399, 488, 0.3}, {401, 492, 0.35}, {397, 495, 0.3}}, {}); pen:gesture({{401, 492, 0.3}, {406, 493, 0.3}}, {})
pen:reload(glint, 0.9); pen:touch(399, 464, {pressure=0.5})
wh = brush{kind="rigger", width=1.2, point=1}
for _, w in ipairs{{{404, 490}, {424, 484}}, {{405, 493}, {426, 494}}, {{392, 493}, {380, 506}}, {{395, 495}, {388, 510}}} do
  wh:reload(white_fur, 0.6); wh:gesture({{w[1][1], w[1][2], 0.4}, {w[2][1], w[2][2], 0.1}}, {})
end
