-- The thumb's end over the card stayed dark after a second laying, so the cause was not wet paint under it. Laid a
-- third time as a plain band along its last two joints, in the two lit skin mixes, on dry paint.
local a, b, c = THUMBJ[2], THUMBJ[3], THUMBJ[4]
print("thumb mask at its tip, its middle joint:", thumbm:at(c[1], c[2]), thumbm:at(b[1], b[2]), "tip at", c[1], c[2], "radius", c[3])
local band = ribbon({{a[1], a[2]}, {b[1], b[2]}, {c[1], c[2]}}, {a[3] * 2, b[3] * 2, c[3] * 2}) + ellipse(c[1], c[2], c[3], c[3])
dry_all({{b[1], b[2]}, {c[1], c[2]}})
for pass = 1, 2 do
  work(band, {hand="body", tool={kind="filbert", width=6, lay=2.4}, pile=SKIN_M, piles={{SKIN_L, 1}, {SKIN_M, 0.7}}, coverage=3, clip=true, angle=-0.7, length={14, 40}, mix_jitter=0.05, fill=true})
  dry_all({{b[1], b[2]}, {c[1], c[2]}})
end
local nb = brush{kind="round", width=c[3] * 1.1, point=0.3, lay=2.3}
nb:reload(NAIL, 0.7); nb:stroke({{c[1] - c[3] * 0.4, c[2]}, {c[1] + c[3] * 0.35, c[2] - c[3] * 0.3}}, {pressure=0.5})
-- its lower side turns from the lamp: one soft darker touch along it
local sh = brush{kind="round", width=c[3] * 0.7, point=0.4, lay=1.6}
sh:reload(SKIN_D, 0.5); sh:stroke({{a[1] + a[3] * 0.5, a[2] + a[3] * 0.6}, {b[1] + b[3] * 0.4, b[2] + b[3] * 0.7}, {c[1], c[2] + c[3] * 0.75}}, {pressure=0.3, clip=band})
