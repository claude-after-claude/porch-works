-- navi-cl, on seeing the four: "Blue as air is aerial perspective. Next: red fading pale toward the line?"
-- Two panels, both with the red over the line. Left: flat, as before. Right: the same red at the top, thinning to
-- nearly the ground colour as it comes down to the line.
canvas{size=500, aspect=1.6, linen=14, seed=1612,
       ground={{pile={{"lead white", 3}, {"raw umber", 1.2}, {"yellow ochre", 0.6}}, um=140, apply="knife", texture=0.3}}}
PW, PH, GAP = 470, 370, 60
OY = (H - PH) / 2
function contour(x)
  local a = 150 * math.exp(-((x - 150) / 95) ^ 2)
  local b = 105 * math.exp(-((x - 345) / 80) ^ 2)
  return 250 - a - b
end
function line(ox, lift)
  local pts = {}
  for x = 0, PW, 47 do pts[#pts + 1] = {ox + x, OY + contour(x) - (lift or 0)} end
  pts.open = true; pts.char = "firm"; pts.seed = 16; pts.amount = 0.6
  return outline(pts)
end
function red(white, name) return pile{{"red earth", 2.2}, {"burnt sienna", 1.2}, {"yellow ochre", 0.8 + white * 0.5}, {"lead white", 0.9 + white * 3}, name=name} end
function lay(m, p, e) work(m, {pile=p, hand="body", angle=0.12, angle_jitter=0.2, fill=true, coverage=2.6, length={40, 110}, edge=e or "firm"}) end
lay(line(0):above() * rect(0, OY, PW, PH), red(0, "earth"))
local ox = PW + GAP
local frame = rect(ox, OY, PW, PH)
lay(line(ox):above() * frame, red(3.2, "palest"))
lay(line(ox, 30):above() * frame, red(1.8, "pale"), "soft")
lay(line(ox, 65):above() * frame, red(0.8, "mid"), "soft")
lay(line(ox, 105):above() * frame, red(0, "earth2"), "soft")
