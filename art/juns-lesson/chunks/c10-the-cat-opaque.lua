-- The wide brush laid almost nothing, so the old lump shows through, and my cutting-in strokes sit on the piano like
-- black worms. Let everything dry. Then: the piano's own mixture over the worms, dry again, and the cat in strokes of a
-- narrower brush carrying more paint, laid side by side along the body.
wait(20 * 24 * 60)
work(rect(325, 418, 400, 40) * above(function(x) return (x < 430) and 430 or 444 end), {hand="broad", tool={kind="filbert", width=18}, angle=1.54, angle_jitter=0.06,
     coverage=2.6, fill=true, length={30, 60}, edge="lost", piles={{walnut, 0.4}, {ebony, 0.7}}})
days = 0
while drying(520, 436) ~= "dry" and days < 150 do wait(3 * 24 * 60); days = days + 3 end
print("waited " .. days)
fb = brush{kind="filbert", width=16, lay=2.5}
function row(dy, p, press)
  fb:reload(p, 1)
  fb:gesture({{432, 468 + dy, press}, {470, 460 + dy, press}, {520, 469 + dy, press}, {568, 460 + dy, press}, {612, 456 + dy, press}, {650, 470 + dy, press * 0.8}}, {wobble=0.8})
end
row(27, grey_fur, 0.85); row(38, grey_fur, 0.8)
fb:reload(warm_fur, 1); fb:gesture({{446, 512, 0.7}, {500, 510, 0.75}, {560, 513, 0.7}, {640, 512, 0.6}}, {wobble=0.6})
row(18, white_fur, 0.85); row(9, white_fur, 0.9); row(0, white_fur, 0.9)
-- haunch
hb = brush{kind="round", width=30, lay=2.5}
for _, p in ipairs{{606, 480}, {590, 488}, {622, 486}, {606, 492}} do hb:reload(white_fur, 1); hb:touch(p[1], p[2], {pressure=0.9}) end
fb:reload(grey_fur, 0.9); fb:gesture({{576, 506, 0.4}, {608, 512, 0.55}, {644, 502, 0.4}}, {})
-- head
hh = brush{kind="round", width=28, lay=2.5}
for _, p in ipairs{{399, 470}, {386, 482}, {392, 476}, {404, 486}, {380, 489}, {410, 476}, {376, 478}} do hh:reload(white_fur, 1); hh:touch(p[1], p[2], {pressure=0.9}) end
hh:reload(grey_fur, 0.7); hh:touch(410, 494, {pressure=0.5}); hh:touch(398, 500, {pressure=0.45})
ear = brush{kind="round", width=20, point=1, lay=3}
ear:load(white_fur, 1); ear:gesture({{385, 460, 0.95}, {386, 448, 0.6}, {388, 433, 0}}, {})
ear:reload(white_fur, 1); ear:gesture({{370, 474, 0.95}, {360, 469, 0.6}, {347, 463, 0}}, {})
inner:reload(pink, 0.9); inner:gesture({{386, 456, 0.8}, {387, 447, 0.4}, {388, 439, 0}}, {})
inner:reload(pink, 0.9); inner:gesture({{367, 473, 0.8}, {358, 469, 0.4}, {351, 465, 0}}, {})
lg = brush{kind="filbert", width=14, lay=2}
for _, g in ipairs{{{452, 500}, {434, 516}, {416, 529}}, {{472, 508}, {458, 526}, {444, 538}}, {{598, 508}, {574, 520}, {548, 526}}} do
  lg:reload(white_fur, 1); lg:gesture({{g[1][1], g[1][2], 0.9}, {g[2][1], g[2][2], 0.85}, {g[3][1], g[3][2], 0.8}}, {})
end
dk:reload(shadow_line, 0.8); dk:gesture({{408, 502, 0.3}, {420, 509, 0.6}, {436, 507, 0.4}}, {})
dk:reload(shadow_line, 0.8); dk:gesture({{427, 468, 0.3}, {424, 486, 0.5}, {430, 500, 0.3}}, {})
dk:reload(shadow_line, 0.8); dk:gesture({{572, 470, 0.2}, {566, 488, 0.5}, {576, 504, 0.4}}, {})
dk:reload(shadow_line, 0.8); dk:gesture({{436, 521, 0.3}, {450, 512, 0.4}}, {})
dk:reload(shadow_line, 0.8); dk:gesture({{566, 514, 0.3}, {586, 510, 0.4}, {600, 502, 0.3}}, {})
