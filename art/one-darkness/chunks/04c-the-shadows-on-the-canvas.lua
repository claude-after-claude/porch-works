-- the raised sleeve's shadow on the canvas, and the brush's, long, thrown up and to the right by a flame below it
clear(); dry_all(AT["canvas"])
SHC = shadow_part("canvas")
if SHC then masses("sh_canvas", SHC, {w=3, angle=0.6, jitter=0.2, length={8, 24}, mj=0.015, over=FIG, at=AT["sh_canvas"]}) end
-- the brush's shadow. The flame is wider than the brush's handle, so the shadow is plain only where the brush is
-- near the canvas, at its tip, and is lost a hand's width away. (Drawn the whole way across, it was a second, longer
-- brush.) A few short strokes in the canvas's own colour a step down, each wider and fainter.
local bs = PT["brush_shadow"]; local bx, by = bs[2][1] - bs[1][1], bs[2][2] - bs[1][2]
for k = 0, 4 do
  local a, b = 0.012 + 0.05 * k, 0.012 + 0.05 * (k + 1.1)
  local x0, y0, x1, y1 = bs[1][1] + bx * a, bs[1][2] + by * a, bs[1][1] + bx * b, bs[1][2] + by * b
  local mx, my = (x0 + x1) / 2, (y0 + y1) / 2
  if MSO["canvas"]:at(mx, my) > 0.5 then
    local p = ladder("canvas3", math.max(0.28, field_t("canvas", mx, my) * (0.60 + 0.08 * k)), "the brush's shadow")
    strokes({{{x0, y0}, {mx, my}, {x1, y1}}}, p, 1.3 + 0.3 * k, {clip=MSO["canvas"], wobble=0.15, load=0.6 - 0.07 * k})
  end
end
