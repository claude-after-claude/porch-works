-- The cat, between where her feet will hang and the pedals: on its side, its back to the piano, legs toward me, head
-- to the left resting on the boards in profile. So one eye shows. meitan did not say what colour the cat is.
fur_d = pile{{"raw umber", 2}, {"bone black", 0.8}, {"lead white", 0.5}, name="fur_d"}
fur_m = pile{{"raw umber", 1.4}, {"lead white", 1.5}, {"yellow ochre", 0.4}, {"bone black", 0.2}, name="fur_m"}
fur_l = pile{{"lead white", 3}, {"yellow ochre", 0.5}, {"raw umber", 0.5}, name="fur_l"}
under = pile{{"raw umber", 2}, {"bone black", 1}, {"burnt sienna", 0.5}, medium=0.4, name="under"}
-- its shadow on the boards first
work(poly({{350, 506}, {420, 516}, {540, 522}, {650, 526}, {730, 512}, {800, 548}, {770, 572}, {700, 540}, {560, 536}, {430, 530}, {352, 516}}, true),
     {hand="glaze", tool={kind="filbert", width=12}, pile=under, coverage=1.4, edge="lost", angle=0.05, angle_jitter=0.2, length={30, 80}})
cat = poly({{356, 486}, {368, 470}, {385, 458}, {398, 452}, {404, 432}, {416, 452}, {430, 462}, {448, 470}, {472, 455}, {502, 461}, {530, 471},
            {570, 456}, {612, 447}, {652, 455}, {690, 478}, {712, 504}, {698, 520}, {642, 525}, {600, 516}, {545, 519}, {484, 523}, {442, 515},
            {420, 512}, {385, 508}, {362, 497}}, true)
function along(x, y) return 0.08 * math.sin((x - 360) / 55) end
work(cat, {hand="body", tool={kind="filbert", width=8}, angle=along, angle_jitter=0.35, coverage=2.6, fill=true, edge="soft", length={10, 26},
     piles={{fur_m, function(x, y) return 1 end},
            {fur_d, function(x, y) return clamp((480 - y) / 30, 0, 1) * 0.9 + clamp((x - 600) / 120, 0, 0.5) end},
            {fur_l, function(x, y) return clamp((y - 492) / 22, 0, 1) * 1.3 * clamp((640 - x) / 100, 0, 1) end}}})
-- the light from the left along the top of the head, the shoulder and the hip
rim = brush("filbert", 5); rim:load(fur_l, 0.7)
rim:gesture({{372, 468, 0.3}, {386, 458, 0.5}, {397, 453, 0.3}}, {})
rim:reload(fur_l, 0.7); rim:gesture({{452, 468, 0.2}, {468, 457, 0.55}, {490, 458, 0.3}}, {})
rim:reload(fur_l, 0.6); rim:gesture({{574, 456, 0.2}, {600, 449, 0.5}, {628, 450, 0.3}}, {})
-- tabby bars over the back and haunch, short, each one a touch dragged down the body
bar = brush("filbert", 4)
for _, b in ipairs{{466, 458}, {486, 461}, {506, 465}, {552, 462}, {574, 458}, {598, 452}, {622, 452}, {646, 458}, {668, 468}} do
  bar:reload(fur_d, 0.6); bar:touch(b[1], b[2], {pressure=0.55, drag={rand(-3, 3), rand(14, 24)}})
end
-- the ear: dark inside
bar:reload(fur_d, 0.7); bar:touch(404, 441, {pressure=0.5, drag={2, 8}})
-- legs toward me: two front, two hind, paler at the paws
leg = brush("filbert", 9)
for _, g in ipairs{{{470, 500}, {452, 520}, {428, 532}}, {{492, 506}, {480, 528}, {462, 542}}, {{640, 505}, {622, 530}, {596, 541}}, {{668, 506}, {660, 532}, {640, 548}}} do
  leg:reload(fur_m, 0.9); leg:gesture({{g[1][1], g[1][2], 0.8}, {g[2][1], g[2][2], 0.7}, {g[3][1], g[3][2], 0.5}}, {})
  local paw = brush("round", 9); paw:load(fur_l, 0.9); paw:touch(g[3][1], g[3][2], {pressure=0.8})
end
-- the tail, along the boards and round toward me
tail = brush("filbert", 8); tail:load(fur_d, 1)
tail:gesture({{704, 508, 0.8}, {742, 520, 0.75}, {776, 540, 0.7}, {782, 560, 0.6}, {764, 572, 0.35}}, {})
