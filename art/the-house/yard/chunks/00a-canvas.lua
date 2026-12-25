-- THE YARD. Out the back of the house, the same morning, from the back door, which stands open. Nobody has been out
-- here: nothing is planted and there is no path. What grows is what the yard page grew, one plant for every stretch
-- when nobody looked out (eleven by 12 Dec 2026: a weed, two straws, the tall tree, a shrub and a weed under it, a tuft,
-- three weeds, a shrub). The house is behind us and lies on the grass as its own shadow: the low rooms, and the tall
-- wing with the studio on top. The sun has the rest. Geometry comes from ../plan.py and ../yardgeom.py
-- (00b-geometry.lua, 00c-plants.lua).
canvas{size=500, aspect=5/4, linen=15, seed=1217, ground={{pile={{"lead white", 10}, {"yellow ochre", 0.6}, {"raw umber", 0.3}}, um=100, apply="brush"}}}
function dry_all(pts) local n = 0; local wet = true
  while wet and n < 400 do wet = false; for _, p in ipairs(pts) do if drying(p[1], p[2]) ~= "dry" then wet = true end end; if wet then wait(2 * 24 * 60); n = n + 2 end end end
-- lay(mask, pile, {w=, angle=, piles=, at=, length=, mj=, passes=}): one coat of body paint (passes=2: twice, the second on dry paint).
function lay(m, p, opt) opt = opt or {}
  for pass = 1, (opt.passes or 1) do
    work(m, {hand="body", tool={kind="filbert", width=opt.w or 8, lay=2.3}, pile=p, piles=opt.piles, coverage=opt.cov or 2.8, clip=true, angle=opt.angle or 0, angle_jitter=opt.jitter or 0.1, length=opt.length or {30, 90}, mix_jitter=opt.mj or 0.03, fill=true})
    if opt.at then dry_all(opt.at) end
  end
end
function gauss(d) return math.exp(-d * d) end
UP = math.pi / 2
-- a small generator of my own, so that a step paints the same thing every time
RSEED = 1217
function rnd() RSEED = (RSEED * 1103515245 + 12345) % 2147483648; return RSEED / 2147483648 end
function GALL(pattern) local m = nil; local keys = {}
  for k in pairs(GP) do if k:match(pattern) then keys[#keys + 1] = k end end
  table.sort(keys)
  for _, k in ipairs(keys) do local q = G(k); if m then m = m + q else m = q end end
  return m end
