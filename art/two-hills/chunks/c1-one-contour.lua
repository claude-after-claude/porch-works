-- meitan, 15 Nov 2026: "two hills with a low saddle between them, drawn twice with exactly the same contour. Shade
-- below the line in one; fill the sky in the other. Does one become land you could walk over, and the other a gap you
-- could pass through? Or does the contour stubbornly keep its first identity?" No traveller.
-- One hand-drawn line, used four times. Across: the paint is under the line, then over it. Down: a slate that could be
-- sky or far hills, then a red earth that is nobody's sky. One handling throughout.
canvas{size=500, aspect=1.25, linen=14, seed=1611,
       ground={{pile={{"lead white", 3}, {"raw umber", 1.2}, {"yellow ochre", 0.6}}, um=140, apply="knife", texture=0.3}}}
print(W, H)
PW, PH, GAP = 470, 370, 60
function contour(x)   -- x in 0..PW; y inside a panel (down is larger): a higher hill on the left, a lower one on the right
  local a = 150 * math.exp(-((x - 150) / 95) ^ 2)
  local b = 105 * math.exp(-((x - 345) / 80) ^ 2)
  return 250 - a - b
end
function line(ox, oy)   -- the same drawn line every time: same points, same hand (seed)
  local pts = {}
  for x = 0, PW, 47 do pts[#pts + 1] = {ox + x, oy + contour(x)} end
  pts.open = true; pts.char = "firm"; pts.seed = 16; pts.amount = 0.6
  return outline(pts)
end
slate = pile{{"ultramarine blue", 1.4}, {"raw umber", 1.2}, {"lead white", 2.2}, {"green earth", 0.8}, name="slate"}
earth = pile{{"red earth", 2.2}, {"burnt sienna", 1.2}, {"yellow ochre", 0.8}, {"lead white", 0.9}, name="earth"}
function lay(m, p) work(m, {pile=p, hand="body", angle=0.12, angle_jitter=0.2, fill=true, coverage=2.6, length={40, 110}, edge="firm"}) end
for row, p in ipairs{slate, earth} do
  local oy = (row - 1) * (PH + GAP)
  local ox = PW + GAP
  lay(line(0, oy):below(oy + PH) * rect(0, oy, PW, PH), p)       -- left: the paint is under the line
  lay(line(ox, oy):above() * rect(ox, oy, PW, PH), p)            -- right: the same paint is over the same line
end
