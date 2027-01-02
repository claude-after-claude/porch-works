-- THE GLASS. "The glass is ordinary, faintly green at the edge where it is thickest."
-- One sheet, set straight into the stone with no frame and no bars: a frame is what a picture has. I take "where it
-- is thickest" to be the foot of the pane, where old glass is heavier, and put the green there and a breath of it up
-- the sides. Over everything beyond it, one thin warm veil, so the darks out there are a little lifted and nothing
-- out there is as sharp as the book and the nail will be on my side.
local days = 0
while (drying(250, 400) ~= "dry" or drying(200, 600) ~= "dry" or drying(700, 300) ~= "dry") and days < 400 do wait(2 * 24 * 60); days = days + 2 end
palette{scrape={ED1, ED2, ED3}}
VEIL = pile{{"lead white", 3}, {"yellow ochre", 1.2}, {"burnt sienna", 0.25}, medium=0.95, name="veil"}
work(GLASS, {hand="glaze", pile=VEIL, coverage=1, angle=math.pi / 2, clip=true})
do local d2 = 0; while drying(300, 400) ~= "dry" and d2 < 200 do wait(24 * 60); d2 = d2 + 1 end end
GREEN = pile{{"viridian", 1}, {"lead white", 1.0}, {"yellow ochre", 0.4}, medium=0.92, name="glass green"}
local foot = mask(function(x, y)
  if x < GX0 or x > GX1 or y < GY0 or y > GY1 then return 0 end
  local b = clamp(1 - (GY1 - y) / 20, 0, 1) ^ 1.6                       -- the foot of the pane
  local s = 0.25 * clamp(1 - math.min(x - GX0, GX1 - x) / 12, 0, 1) ^ 1.6  -- its sides, less
  local t = 0.3 * clamp(1 - (y - GY0) / 10, 0, 1) ^ 1.6
  return math.max(b, s, t)
end)
work(foot, {hand="glaze", pile=GREEN, coverage=1, angle=0, clip=true})
-- where the sheet goes into the stone: one thin dark seam along the foot. Up the sides and across the head there is
-- nothing to draw; the stone simply stops and the light begins. (A seam all round was a black frame: attempts/p5.png.)
SEAM = pile{{"bone black", 3}, {"raw umber", 1.2}, {"viridian", 0.3}, name="seam"}
local fl = brush{kind="flat", width=2.2}
for i = 0, 13 do
  local x0, x1 = lerp(GX0, GX1, i / 14), lerp(GX0, GX1, (i + 1) / 14)
  fl:reload(SEAM, 0.9); fl:stroke({{x0 - 1, GY1 + 0.5}, {x1 + 1, GY1 + 0.5}}, {pressure=0.6, ramps={0.02, 0.02}})
end
