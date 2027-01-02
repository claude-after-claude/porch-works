-- The far deck came out darker than the near, and the blender spilled it past the right-hand railing. The whole deck
-- again, near to far, in fifteen bands each a little further into the fog, darkest at my feet; clipped to the deck and
-- with no blender. Then its seams, a little light lying on the wet, and the far railings once more over the spill.
days = 0
while (drying(330, 400) ~= "dry" or drying(560, 440) ~= "dry" or drying(300, 600) ~= "dry") and days < 200 do wait(3 * 24 * 60); days = days + 3 end
print("waited " .. days)
-- the spill outside the right-hand railing goes back to fog first
work(poly({{548, 425}, {600, 428}, {600, 470}, {566, 468}, {540, 446}}, true), {hand="body", tool={kind="filbert", width=9}, angle=0.05, angle_jitter=0.2, coverage=3, fill=true,
     length={15, 40}, edge="soft", piles=fog_here})
cuts = {0.8, 1.6, 2.4, 3.2, 4, 4.8, 5.6, 6.5, 7.5, 8.6, 9.8, 11, 12.4, 14, 16, 19}
for i = 1, #cuts - 1 do
  local a = math.max(0.05, air((cuts[i] + cuts[i + 1]) / 2))
  work(deck_between(cuts[i], cuts[i + 1], 1), {hand="body", tool={kind="filbert", width=(i < 6) and 14 or 9}, angle=board_angle, angle_jitter=0.05, coverage=3, fill=true,
       length={30, 110}, edge="soft", clip=deck_m, pile=into_fog(WET, a, "deck" .. i)})
end
days = 0
while (drying(330, 400) ~= "dry" or drying(300, 600) ~= "dry" or drying(600, 700) ~= "dry") and days < 200 do wait(3 * 24 * 60); days = days + 3 end
print("waited " .. days)
-- seams between the boards: a dark line and, on the near ones, the wet edge beside it catching the light
SEAM = {{"bone black", 2}, {"raw umber", 0.6}}
LIGHT = {{"lead white", 3}, {"cobalt blue", 0.3}, {"raw umber", 0.3}}
s = 0.9
while s < 13 do
  local x1, y1, z = LL(s, 0); local x2, y2 = RR(s, 0)
  local a = air(s)
  line({{x1, y1}, {(x1 + x2) / 2, (y1 + y2) / 2}, {x2, y2}}, into_fog(SEAM, math.min(0.92, a + 0.05), "seam"), math.max(1, thick(0.012, z)), 0.6)
  if s < 6 then line({{x1, y1 + thick(0.02, z)}, {(x1 + x2) / 2, (y1 + y2) / 2 + thick(0.02, z)}, {x2, y2 + thick(0.02, z)}}, into_fog(LIGHT, 0.2 + a, "edge"), 1, 0.3) end
  s = s + ((s < 4) and 0.15 or (s < 7) and 0.3 or 0.6)
end
-- light lying on the wet, from the left: a few long soft strokes along the boards, more of them further off
shine = brush{kind="filbert", width=20, lay=0.6}
for _, q in ipairs{{2.2, -1.2, 0.3}, {3.1, -1.0, 0.4}, {3.9, -1.3, 0.2}, {5.0, -1.2, 0.5}, {6.2, -1.3, 0.6}, {7.6, -1.3, 0.9}, {9.2, -1.3, 1.1}, {1.5, 0.2, 1.0}} do
  local sA, XA, XB = q[1], q[2], q[3]
  local x1, y1 = proj(sA, -K * sA * sA + XA, 0); local x2, y2 = proj(sA, -K * sA * sA + XB, 0)
  shine:reload(into_fog(LIGHT, 0.35, "shine"), 0.5)
  shine:gesture({{x1, y1, 0.35}, {(x1 + x2) / 2, (y1 + y2) / 2, 0.3}, {x2, y2, 0.05}}, {})
end
WIDER = 1.2
railing(LL, 2.6, 30, apricot_sh, ines_sh)
railing(RR, JOIN + PITCH_BAR, 30, apricot, ines)
WIDER = 1
