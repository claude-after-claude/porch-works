-- Left: every branch bent. Each is one gesture, pressed at the fork and lifted to nothing downwind.
wait(6 * 24 * 60)
bark = pile{{"bone black", 2}, {"raw umber", 2}, {"Prussian blue", 0.4}, {"lead white", 0.25}, name="bark"}
leaf_d = pile{{"viridian", 2}, {"raw umber", 1.2}, {"yellow ochre", 0.9}, {"bone black", 0.4}, name="leaf_d"}
leaf_l = pile{{"viridian", 1.2}, {"cadmium yellow", 1.2}, {"yellow ochre", 0.8}, {"lead white", 0.8}, name="leaf_l"}
limb = brush{kind="round", width=11, point=1}
twig = brush{kind="round", width=4, point=1}
function grow(b, pts, w) b:load(bark, 0.9); b:gesture(pts, {wobble=w or 3}) end
-- the trunk leans out of the ground and is laid over further with height
grow(limb, {{150, 418, 1}, {156, 380, 1}, {170, 335, 0.9}, {196, 292, 0.8}, {238, 250, 0.65}, {298, 220, 0.5}, {372, 204, 0.3}, {432, 202, 0}})
grow(limb, {{146, 420, 0.9}, {152, 390, 0.8}, {162, 352, 0.5}, {176, 322, 0}}, 1)          -- weight at the foot
bent = {
  {{158, 372, 0.55}, {186, 352, 0.45}, {236, 346, 0.3}, {292, 352, 0.15}, {338, 362, 0}},   -- low, drooping in the lee
  {{172, 332, 0.6}, {204, 304, 0.5}, {262, 290, 0.35}, {328, 290, 0.15}, {376, 296, 0}},
  {{198, 290, 0.6}, {240, 264, 0.5}, {308, 252, 0.3}, {378, 254, 0.12}, {426, 260, 0}},
  {{240, 250, 0.5}, {278, 214, 0.42}, {338, 190, 0.3}, {404, 184, 0.12}, {452, 188, 0}},
  {{300, 220, 0.4}, {336, 190, 0.3}, {388, 168, 0.18}, {436, 162, 0}},
  {{182, 314, 0.4}, {176, 288, 0.34}, {190, 264, 0.25}, {226, 246, 0.12}, {262, 238, 0}},   -- set out to windward, turned back
  {{214, 272, 0.35}, {214, 240, 0.28}, {236, 216, 0.18}, {276, 204, 0.08}, {310, 200, 0}},
}
for _, pts in ipairs(bent) do grow(limb, pts) end
tips = {}
for i, pts in ipairs(bent) do                       -- twigs off each branch, all combed the same way
  for k = 2, #pts - 1 do
    local x, y = pts[k][1], pts[k][2]
    local up = (k % 2 == 0) and -1 or 1
    local t = {{x, y, 0.5}, {x + 20, y + up * 9, 0.35}, {x + 46, y + up * 11, 0.15}, {x + 74, y + up * 8, 0}}
    grow(twig, t, 2)
    tips[#tips + 1] = {x + 46, y + up * 11}; tips[#tips + 1] = {x + 74, y + up * 8}
  end
  tips[#tips + 1] = {pts[#pts][1], pts[#pts][2]}
end
print(#tips, "tips")
