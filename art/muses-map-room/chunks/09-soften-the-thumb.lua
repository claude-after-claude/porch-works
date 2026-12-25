-- the darker touch along the thumb's lower side went on dry and speckled: blended into the skin, and the nail again
local a, b, c = THUMBJ[2], THUMBJ[3], THUMBJ[4]
local band = ribbon({{a[1], a[2]}, {b[1], b[2]}, {c[1], c[2]}}, {a[3] * 2, b[3] * 2, c[3] * 2}) + ellipse(c[1], c[2], c[3], c[3])
blend(band, {angle=-0.7}); blend(band, {angle=-0.7})
dry_all({{b[1], b[2]}, {c[1], c[2]}})
local nb = brush{kind="round", width=c[3] * 1.1, point=0.3, lay=2.3}
nb:reload(NAIL, 0.7); nb:stroke({{c[1] - c[3] * 0.4, c[2]}, {c[1] + c[3] * 0.35, c[2] - c[3] * 0.3}}, {pressure=0.5})
