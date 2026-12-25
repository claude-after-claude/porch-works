-- NOTME'S TWO. Two lobster-people face to face; each sees only the other's face; behind each, a different half of
-- one island; they are the same person. I painted it as the two things that are seen: on the left what the one
-- looking north sees, on the right what the one looking south sees, with bare canvas between. The sun is low in the
-- west-south-west, so the one seen from the south side stands in full light and the one seen from the north side is
-- dark with a rim. The horizon is at eye height and they are the same height, so it passes through the eyes.
canvas{size=500, aspect=8/5, linen=15, seed=712, ground={{pile={{"lead white", 10}, {"yellow ochre", 0.6}, {"raw umber", 0.3}}, um=100, apply="brush"}}}
HZ = 300; CXN = 322; CXS = 678; F = 800
LP = rect(0, -10, 492, 660); RP = rect(508, -10, 492, 660)
function dry_all(pts) local n = 0; local wet = true
  while wet and n < 400 do wet = false; for _, p in ipairs(pts) do if drying(p[1], p[2]) ~= "dry" then wet = true end end; if wet then wait(2 * 24 * 60); n = n + 2 end end end
function lay(m, p, opt) opt = opt or {}
  if KEEP then m = m * KEEP end
  for pass = 1, (opt.passes or 2) do
    work(m, {hand="body", tool={kind="filbert", width=opt.w or 8, lay=2.3}, pile=p, piles=opt.piles, coverage=opt.cov or 2.8, clip=true, angle=opt.angle or 0, angle_jitter=opt.jitter or 0.1, length=opt.length or {30, 90}, mix_jitter=opt.mj or 0.03, fill=true})
    if opt.at then dry_all(opt.at) end
  end
end
function headm(cx)
  local h = {{0, 176}, {14, 194}, {36, 203}, {62, 215}, {84, 241}, {96, 283}, {98, 326}, {92, 368}, {78, 404}, {56, 430}, {28, 444}, {0, 448}}
  local p = {}
  for i = 1, #h do p[#p + 1] = {cx + h[i][1], h[i][2]} end
  for i = #h - 1, 2, -1 do p[#p + 1] = {cx - h[i][1], h[i][2]} end
  return poly(p, true) + poly{{cx - 12, 202}, {cx, 166}, {cx + 12, 202}}
end
function neckm(cx) return poly{{cx - 44, 425}, {cx + 44, 425}, {cx + 54, 492}, {cx - 54, 492}} end
function torsom(cx) return poly{{cx - 152, 660}, {cx - 138, 528}, {cx - 72, 478}, {cx + 72, 478}, {cx + 138, 528}, {cx + 152, 660}} end
HN, KN, TN = headm(CXN), neckm(CXN), torsom(CXN)
HS, KS, TS = headm(CXS), neckm(CXS), torsom(CXS)
-- thick light paint under the figures comes through them as specks, so the islands and blocks stop short of them
NOF = -((HN + KN + TN + HS + KS + TS):shrink(3))
SKYN = pile{{"lead white", 10}, {"yellow ochre", 0.35}, {"viridian", 0.07}, {"raw umber", 0.12}, name="north sky"}
SKYNC = pile{{"lead white", 10}, {"yellow ochre", 0.3}, {"cobalt blue", 0.08}, {"raw umber", 0.12}, name="north sky, cooler"}
SKYS = pile{{"lead white", 10}, {"Naples yellow", 0.22}, {"yellow ochre", 0.1}, {"raw umber", 0.04}, name="south sky"}
SKYSW = pile{{"lead white", 10}, {"Naples yellow", 0.45}, {"yellow ochre", 0.1}, name="south sky, toward the sun"}
GNDN = pile{{"viridian", 1.3}, {"lead white", 6}, {"yellow ochre", 0.6}, {"raw umber", 0.6}, name="ground, north"}
GNDNB = pile{{"viridian", 1.0}, {"lead white", 6}, {"yellow ochre", 1.0}, {"raw umber", 0.5}, name="ground, north, yellower"}
GNDS = pile{{"viridian", 1.2}, {"lead white", 5}, {"yellow ochre", 0.5}, {"raw umber", 0.9}, {"bone black", 0.1}, name="ground, south"}
GNDSG = pile{{"viridian", 0.8}, {"lead white", 7}, {"yellow ochre", 0.6}, {"raw umber", 0.5}, {"Naples yellow", 0.6}, name="ground, south, glare"}
skyNm = LP * rect(-10, -10, 520, HZ + 10); gndNm = LP * rect(-10, HZ, 520, 360)
skySm = RP * rect(490, -10, 520, HZ + 10); gndSm = RP * rect(490, HZ, 520, 360)
function sky_and_ground()
  lay(skyNm, SKYN, {w=14, passes=1, length={60, 160}, mj=0.1, piles={{SKYN, 1}, {SKYNC, function(x, y) return 0.6 * clamp((230 - y) / 230, 0, 1) end}}})
  lay(skySm, SKYS, {w=14, passes=1, length={60, 160}, mj=0.1, piles={{SKYS, 1}, {SKYSW, function(x, y) return 1.0 * clamp((x - 620) / 380, 0, 1) * clamp((y - 20) / 280, 0.2, 1) end}}})
  lay(gndNm, GNDN, {w=12, passes=1, length={80, 220}, jitter=0.015, mj=0.2, piles={{GNDN, 1}, {GNDNB, 0.6}}})
  lay(gndSm, GNDS, {w=12, passes=1, length={80, 220}, jitter=0.015, mj=0.2, piles={{GNDS, 1}, {GNDSG, function(x, y) return 1.5 * clamp((x - 640) / 360, 0, 1) * clamp((380 - y) / 80, 0.15, 1) end}}})
end
DRY = {{100, 100}, {400, 60}, {250, 500}, {60, 560}, {600, 80}, {900, 150}, {560, 520}, {940, 560}}
sky_and_ground()
