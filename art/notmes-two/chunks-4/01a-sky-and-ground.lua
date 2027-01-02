-- NOTME'S TWO, FOURTH BUILD: the third with the shoulders changed. notme: "There was no wall. It was two shoulders,
-- one on each side of the head, separate blocks with rounded corners whose tops slope down and away from the jaw,
-- like someone shrugging in armour. Between them the chest sits lower, mostly hidden under the head. Nothing runs
-- straight across."
-- From the third build (the second, with three things changed: the eyes are set in the shell, half inside its
-- outline; the mouth is two pincers with a fringe of points; the shoulders are hard plates with a straight top).
-- From the second build: What notme saw, corrected (words.txt, second part): the light is the same on both and
-- nothing about the faces tells them apart; the only difference between the two pictures is what is behind the
-- head. We look a little down at each other, so the horizon crosses at the base of the antennae and the face sits
-- against the green ground. No neck: wide red armour fills the bottom. A beard of short pale hooks. Big glossy
-- eyes that stand out from the sides of the head, one white glint each. A blue sky going peach, a few clouds.
canvas{size=500, aspect=8/5, linen=15, seed=1207, ground={{pile={{"lead white", 10}, {"yellow ochre", 0.6}, {"raw umber", 0.3}}, um=100, apply="brush"}}}
HZ = 236; CXL = 246; CXR = 754; CXS = {CXL, CXR}
LP = rect(0, -10, 492, 660); RP = rect(508, -10, 492, 660); BOTH = LP + RP
function dry_all(pts) local n = 0; local wet = true
  while wet and n < 400 do wet = false; for _, p in ipairs(pts) do if drying(p[1], p[2]) ~= "dry" then wet = true end end; if wet then wait(2 * 24 * 60); n = n + 2 end end end
function lay(m, p, opt) opt = opt or {}
  if KEEP then m = m * KEEP end
  for pass = 1, (opt.passes or 2) do
    work(m, {hand="body", tool={kind="filbert", width=opt.w or 8, lay=2.3}, pile=p, piles=opt.piles, coverage=opt.cov or 2.8, clip=true, angle=opt.angle or 0, angle_jitter=opt.jitter or 0.1, length=opt.length or {30, 90}, mix_jitter=opt.mj or 0.03, fill=true})
    if opt.at then dry_all(opt.at) end
  end
end
function headm(cx, dx, dy) dx = dx or 0; dy = dy or 0
  local h = {{0, 236}, {30, 238}, {58, 248}, {80, 268}, {92, 300}, {96, 340}, {90, 380}, {76, 416}, {54, 444}, {28, 460}, {0, 465}}
  local p = {}
  for i = 1, #h do p[#p + 1] = {cx + dx + h[i][1], h[i][2] + dy} end
  for i = #h - 1, 2, -1 do p[#p + 1] = {cx + dx - h[i][1], h[i][2] + dy} end
  return poly(p, true) + poly{{cx + dx - 11, 246 + dy}, {cx + dx, 221 + dy}, {cx + dx + 11, 246 + dy}}
end
function shoulder(cx, s)
  return poly({{cx + s * 58, 456}, {cx + s * 66, 426}, {cx + s * 86, 412}, {cx + s * 122, 414}, {cx + s * 200, 444}, {cx + s * 270, 474}, {cx + s * 270, 690}, {cx + s * 62, 690}}, true)
end
function chest(cx) return rect(cx - 62, 456, 124, 240) end
function armm(cx) return shoulder(cx, -1) + shoulder(cx, 1) + chest(cx) end
EX, EY, ER = 84, 300, 24
function eyem(cx, s) return ellipse(cx + s * EX, EY, ER, ER) end
HEAD = {headm(CXL), headm(CXR)}; ARM = {armm(CXL) * LP, armm(CXR) * RP}
EYES = {eyem(CXL, -1) + eyem(CXL, 1), eyem(CXR, -1) + eyem(CXR, 1)}
-- thick light paint under the figures comes through them as specks, so everything behind stops short of them
NOF = -((HEAD[1] + HEAD[2] + ARM[1] + ARM[2] + EYES[1] + EYES[2]):shrink(3))
SKYB = pile{{"lead white", 8}, {"cobalt blue", 0.35}, name="sky, top"}
SKYM = pile{{"lead white", 10}, {"cobalt blue", 0.12}, {"Naples yellow", 0.15}, name="sky, middle"}
SKYP = pile{{"lead white", 10}, {"vermilion", 0.06}, {"Naples yellow", 0.45}, {"yellow ochre", 0.15}, name="sky, peach at the horizon"}
GND = pile{{"viridian", 1.3}, {"lead white", 6}, {"yellow ochre", 0.6}, {"raw umber", 0.6}, name="ground"}
GNDB = pile{{"viridian", 1.0}, {"lead white", 6}, {"yellow ochre", 1.0}, {"raw umber", 0.5}, name="ground, yellower"}
GNDF = pile{{"viridian", 0.9}, {"lead white", 8}, {"yellow ochre", 0.6}, {"raw umber", 0.4}, name="ground, far"}
skym = BOTH * rect(-10, -10, 1020, HZ + 10); gndm = BOTH * rect(-10, HZ, 1020, 440)
function sky_and_ground()
  lay(skym, SKYM, {w=14, passes=1, length={60, 160}, jitter=0.04, mj=0.12, piles={
    {SKYB, function(x, y) return clamp((125 - y) / 125, 0, 1) end},
    {SKYM, function(x, y) return clamp(1 - math.abs(y - 125) / 95, 0, 1) end},
    {SKYP, function(x, y) return clamp((y - 135) / 90, 0, 1) end}}})
  lay(gndm, GND, {w=12, passes=1, length={80, 220}, jitter=0.015, mj=0.2, piles={{GND, 1}, {GNDB, 0.6}, {GNDF, function(x, y) return 1.8 * clamp((300 - y) / 64, 0, 1) end}}})
end
DRY = {{100, 100}, {400, 60}, {250, 200}, {60, 560}, {600, 80}, {900, 150}, {560, 320}, {940, 300}, {30, 300}, {470, 280}}
sky_and_ground()
