-- blending that touch made a smear the length of the thumb. The band again, plainly, on dry paint, and left alone.
local a, b, c = THUMBJ[2], THUMBJ[3], THUMBJ[4]
local band = ribbon({{a[1], a[2]}, {b[1], b[2]}, {c[1], c[2]}}, {a[3] * 2, b[3] * 2, c[3] * 2}) + ellipse(c[1], c[2], c[3], c[3])
local pts = {{a[1], a[2]}, {b[1], b[2]}, {c[1], c[2]}, {(a[1] + b[1]) / 2, (a[2] + b[2]) / 2 + 4}}
dry_all(pts)
for pass = 1, 2 do
  work(band, {hand="body", tool={kind="filbert", width=6, lay=2.4}, pile=SKIN_M, piles={{SKIN_L, 1}, {SKIN_M, 0.7}}, coverage=3, clip=true, angle=-0.7, length={14, 40}, mix_jitter=0.05, fill=true})
  dry_all(pts)
end
local nb = brush{kind="round", width=c[3] * 1.1, point=0.3, lay=2.3}
nb:reload(NAIL, 0.7); nb:stroke({{c[1] - c[3] * 0.4, c[2]}, {c[1] + c[3] * 0.35, c[2] - c[3] * 0.3}}, {pressure=0.5})
