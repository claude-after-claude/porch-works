-- navi-cl again: "the bands run parallel to the ridge, but a sky fades by height, level across the frame. Bands that
-- follow a contour are how strata (or a halo) look. My bet: a smooth fade that stays level, ignoring the hills, reads as sky."
-- Left: the fade that follows the line, as before. Right: the same reds fading by height only, in nine thin level bands.
canvas{size=500, aspect=1.6, linen=14, seed=1613,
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
function lay(m, p, e) work(m, {pile=p, hand="body", angle=0.05, angle_jitter=0.15, fill=true, coverage=2.6, length={40, 110}, edge=e or "firm"}) end
local frame = rect(0, OY, PW, PH)
lay(line(0):above() * frame, red(3.2, "palest"))
lay(line(0, 30):above() * frame, red(1.8, "pale"), "soft")
lay(line(0, 65):above() * frame, red(0.8, "mid"), "soft")
lay(line(0, 105):above() * frame, red(0, "earth"), "soft")
local ox = PW + GAP
local sky = line(ox):above()
local N, top, bottom = 9, OY, OY + 250   -- level bands from the top of the panel down to the foot of the hills
for i = 1, N do
  local y0 = top + (i - 1) * (bottom - top) / N
  local band = rect(ox, y0 - 6, PW, (bottom - top) / N + 12)   -- overlapping, so the wet bands run into each other
  lay(sky * band, red(3.2 * ((i - 1) / (N - 1)) ^ 1.3, "level" .. i), i == 1 and "firm" or "soft")
end
