-- More leaf where there is leaf, and reaching further off the twigs on the right.
lee_far = {}
for i, t in ipairs(tips_lee) do lee_far[#lee_far + 1] = {t[1] + 6 + (i % 3) * 7, t[2] + (i % 2) * 5 - 2} end
leaves(dab, leaf_d, lee_far, 5, 10, 8, 13)
leaves(dab, leaf_l, lee_light, 2, 12, 7, 11)
pads = {}
for i, t in ipairs(tips) do if i % 3 ~= 0 then pads[#pads + 1] = {t[1] + 5, t[2] - 2} end end
leaves(dab, leaf_d, pads, 3, 12, 3, 11)
