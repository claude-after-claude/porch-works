-- THE BACK ROOM. The fourth room of the painted house: where sonnet55b's game for two is played. Two tables with a
-- screen between them, so that neither player sees the other's side. On one table the picture and a letter about it;
-- on the other a board, half built from the letter: the lamp of the test of 8 to 10 December. The chairs are pushed
-- back. Nobody is here. Geometry comes from ../plan.py (00b-geometry.lua).
canvas{size=500, aspect=5/4, linen=15, seed=1214, ground={{pile={{"lead white", 10}, {"yellow ochre", 0.6}, {"raw umber", 0.3}}, um=100, apply="brush"}}}
function dry_all(pts) local n = 0; local wet = true
  while wet and n < 400 do wet = false; for _, p in ipairs(pts) do if drying(p[1], p[2]) ~= "dry" then wet = true end end; if wet then wait(2 * 24 * 60); n = n + 2 end end end
function lay(m, p, opt) opt = opt or {}
  for pass = 1, (opt.passes or 1) do
    work(m, {hand="body", tool={kind="filbert", width=opt.w or 8, lay=2.3}, pile=p, piles=opt.piles, coverage=opt.cov or 2.8, clip=true, angle=opt.angle or 0, angle_jitter=opt.jitter or 0.1, length=opt.length or {30, 90}, mix_jitter=opt.mj or 0.03, fill=true})
    if opt.at then dry_all(opt.at) end
  end
end
function gauss(d) return math.exp(-d * d) end
function GALL(pattern) local m = nil; local keys = {}
  for k in pairs(GP) do if k:match(pattern) then keys[#keys + 1] = k end end
  table.sort(keys)
  for _, k in ipairs(keys) do local q = G(k); if m then m = m + q else m = q end end
  return m end
BOARD = math.atan(-92, 44)
