-- The light on the wet came out as seven white planks. Off with the knife while they are wet, the boards under them
-- again in their own mixtures, and the seams drawn back across. The wet will have to be said by the seams alone.
-- And the patch of fog I put back outside the right-hand railing is paler than the fog round it: a thin grey over it.
k = knife{width=26}
strokes = {{2.2, -1.2, 0.3}, {3.1, -1.0, 0.4}, {3.9, -1.3, 0.2}, {5.0, -1.2, 0.5}, {6.2, -1.3, 0.6}, {7.6, -1.3, 0.9}, {9.2, -1.3, 1.1}, {1.5, 0.2, 1.0}}
for _, q in ipairs(strokes) do
  local x1, y1 = proj(q[1], -K * q[1] ^ 2 + q[2] - 0.15, 0); local x2, y2 = proj(q[1], -K * q[1] ^ 2 + q[3] + 0.2, 0)
  k:scrape({{x1, y1}, {(x1 + x2) / 2, (y1 + y2) / 2}, {x2, y2}}, {pressure=1}); k:wipe()
  k:scrape({{x1, y1 + 3}, {x2, y2 + 3}}, {pressure=1}); k:wipe()
end
mend = brush{kind="filbert", width=22, lay=2.5}
for _, q in ipairs(strokes) do
  local _, _, z = proj(q[1], 0, 0)
  local x1, y1 = proj(q[1], -K * q[1] ^ 2 + q[2] - 0.15, 0); local x2, y2 = proj(q[1], -K * q[1] ^ 2 + q[3] + 0.2, 0)
  mend:reload(into_fog(WET, math.max(0.05, air(q[1])), "mend"), 1)
  mend:gesture({{x1, y1, 0.9}, {(x1 + x2) / 2, (y1 + y2) / 2, 0.9}, {x2, y2, 0.85}}, {})
end
s = 0.9
while s < 13 do
  local x1, y1, z = LL(s, 0); local x2, y2 = RR(s, 0)
  line({{x1, y1}, {(x1 + x2) / 2, (y1 + y2) / 2}, {x2, y2}}, into_fog(SEAM, math.min(0.92, air(s) + 0.05), "seam"), math.max(1, thick(0.012, z)), 0.6)
  s = s + ((s < 4) and 0.15 or (s < 7) and 0.3 or 0.6)
end
work(poly({{540, 425}, {625, 425}, {630, 480}, {585, 480}, {545, 450}}, true), {hand="glaze", tool={kind="filbert", width=14}, angle=0.05, angle_jitter=0.2, coverage=1.3,
     length={20, 60}, edge="lost", piles={{fog_cool, 0.7}, {fog_deep, 0.5}}})
