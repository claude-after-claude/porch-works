-- its eye: a white disc, twice, a black one, and one touch of light; each on dry paint
clear(); dry_all(DUCK_AT)
local wh, bk = mix("glint"), mix("black")
local ex, ey = F.eye[1], F.eye[2]
dab(ex, ey, wh, 6.4); dry_all({{ex, ey}}); dab(ex, ey, wh, 6.0); dry_all({{ex, ey}})
dab(ex - 0.5, ey + 0.2, bk, 3.8); dry_all({{ex, ey}}); dab(ex - 0.5, ey + 0.2, bk, 3.4); dry_all({{ex, ey}})
dab(ex - 1.3, ey - 0.8, wh, 1.2)
