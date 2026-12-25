-- The cat again, built as a cat this time: a head a quarter of its length turned to face me with the crown to the
-- upper left, a neck, a shoulder, a dip, a big haunch with the hind foot folded forward, front legs out, tail round.
-- Light from the left: the top of each form pale, the side toward me in soft shadow, the belly warm off the boards.
fur_mid = pile{{"raw umber", 1.6}, {"lead white", 1.1}, {"yellow ochre", 0.35}, {"bone black", 0.25}, name="fur_mid"}
fur_w   = pile{{"lead white", 2.4}, {"yellow ochre", 0.9}, {"raw umber", 0.5}, {"burnt sienna", 0.25}, name="fur_w"}
body_m = poly({{425, 462}, {445, 452}, {465, 449}, {492, 453}, {520, 462}, {552, 452}, {585, 445}, {618, 449}, {642, 462}, {660, 485},
               {662, 508}, {640, 520}, {596, 523}, {560, 515}, {530, 506}, {500, 512}, {470, 518}, {440, 516}, {426, 505}, {420, 485}}, true)
head_m = ellipse(392, 478, 34, 31)
ear_a = poly({{372, 457}, {386, 437}, {399, 453}})
ear_b = poly({{363, 483}, {351, 465}, {370, 459}})
work(ribbon({{372, 510}, {430, 521}, {520, 519}, {600, 528}, {664, 522}, {720, 530}}, 9), {hand="glaze", tool={kind="filbert", width=9}, pile=under, coverage=1.2,
     edge="lost", angle=0.03, angle_jitter=0.15, length={20, 50}})
function fur_dir(x, y) return 0.12 * math.sin((x - 420) / 40) + 0.1 end
work(body_m, {hand="body", tool={kind="filbert", width=7}, pile=fur_mid, angle=fur_dir, angle_jitter=0.3, coverage=2.8, fill=true, edge="soft", length={9, 22}})
work(body_m * rect(436, 486, 232, 26), {hand="body", tool={kind="filbert", width=7}, pile=fur_d, angle=fur_dir, angle_jitter=0.3, coverage=1.1, edge="lost", length={9, 20}})
work(body_m * rect(628, 440, 40, 80), {hand="body", tool={kind="filbert", width=7}, pile=fur_d, angle=1.2, angle_jitter=0.3, coverage=1.0, edge="lost", length={9, 20}})
-- the haunch: a round thigh in front of the body, pale on top
work(ellipse(610, 487, 40, 27), {hand="body", tool={kind="filbert", width=7}, pile=fur_mid, angle=0.5, angle_jitter=0.4, coverage=2.2, fill=true, edge="soft", length={9, 20}})
top = brush("filbert", 7)
function lit(pts, p, n)
  for i = 1, #pts do
    if i % 2 == 1 then top:reload(p, 0.7) end
    top:touch(pts[i][1], pts[i][2], {pressure=0.55, drag={pts[i][3] or 2, pts[i][4] or 9}})
  end
end
lit({{436, 458}, {448, 453}, {460, 451}, {473, 452}, {486, 454}, {500, 458}, {540, 458}, {554, 454}, {568, 450}, {582, 448}, {596, 448}, {610, 450}, {624, 454}}, fur_l)
lit({{584, 468, 3, 7}, {598, 464, 3, 7}, {612, 463, 3, 7}, {626, 466, 3, 7}}, fur_l)
lit({{474, 514, 2, -8}, {490, 511, 2, -8}, {506, 509, 2, -8}, {522, 505, 2, -7}, {540, 508, 2, -7}, {556, 513, 2, -7}}, fur_w)
-- the head and its ears
work(head_m + ear_a + ear_b, {hand="body", tool={kind="filbert", width=6}, pile=fur_mid, angle=0.9, angle_jitter=0.5, coverage=2.8, fill=true, edge="firm", length={7, 16}})
work(head_m * poly({{350, 440}, {420, 440}, {395, 478}, {360, 500}, {345, 480}}), {hand="body", tool={kind="filbert", width=6}, pile=fur_l, angle=0.9, angle_jitter=0.5, coverage=1.5, edge="lost", length={7, 14}})
work(head_m * poly({{405, 495}, {430, 470}, {432, 512}, {390, 514}}), {hand="body", tool={kind="filbert", width=6}, pile=fur_d, angle=0.9, angle_jitter=0.5, coverage=1.0, edge="lost", length={7, 14}})
-- legs and paws
leg2 = brush("filbert", 11)
for _, g in ipairs{{{454, 500}, {436, 515}, {420, 527}}, {{470, 508}, {458, 524}, {446, 535}}, {{596, 506}, {576, 518}, {554, 525}}} do
  leg2:reload(fur_mid, 1); leg2:gesture({{g[1][1], g[1][2], 0.85}, {g[2][1], g[2][2], 0.8}, {g[3][1], g[3][2], 0.7}}, {})
  local paw = brush("round", 12); paw:load(fur_l, 1); paw:touch(g[3][1] - 2, g[3][2] + 1, {pressure=0.85, drag={-4, 1}})
end
tail2 = brush("filbert", 9); tail2:load(fur_d, 1)
tail2:gesture({{660, 496, 0.85}, {694, 510, 0.8}, {728, 526, 0.75}, {736, 545, 0.65}, {712, 556, 0.5}, {684, 553, 0.3}}, {})
