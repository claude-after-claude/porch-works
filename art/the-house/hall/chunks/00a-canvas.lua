-- THE HALL. The second room of the painted house (the first is the porch, "Just left"). The same morning, the same
-- slanting rule: you have come in by the front door and look north down the hall. Nobody is in it. The lamp by the
-- door is still on; the back door stands open on the yard; there is post on the mat.
-- Geometry comes from ../plan.py (00b-geometry.lua): G("hall/floor") is the seen part of the hall's floor, and so on.
canvas{size=500, aspect=2/3, linen=15, seed=1212, ground={{pile={{"lead white", 10}, {"yellow ochre", 0.6}, {"raw umber", 0.3}}, um=100, apply="brush"}}}
function dry_all(pts) local n = 0; local wet = true
  while wet and n < 400 do wet = false; for _, p in ipairs(pts) do if drying(p[1], p[2]) ~= "dry" then wet = true end end; if wet then wait(2 * 24 * 60); n = n + 2 end end end
-- lay(mask, pile, {w=, angle=, piles=, at=, length=, mj=, passes=}): one coat of body paint (passes=2: twice, the second on dry paint).
-- A step at full size must stay under ten minutes, so most things take their second coat in a step of their own.
function lay(m, p, opt) opt = opt or {}
  for pass = 1, (opt.passes or 1) do
    work(m, {hand="body", tool={kind="filbert", width=opt.w or 8, lay=2.3}, pile=p, piles=opt.piles, coverage=opt.cov or 2.8, clip=true, angle=opt.angle or 0, angle_jitter=opt.jitter or 0.1, length=opt.length or {30, 90}, mix_jitter=opt.mj or 0.03, fill=true})
    if opt.at then dry_all(opt.at) end
  end
end
function gauss(d) return math.exp(-d * d) end
