-- THE STUDIO. Upstairs in the wing, where the stairs from the hall arrive. The same morning: the sun comes in at the
-- three east windows and lies on the floor in three sharp patches. An easel with an empty primed canvas stands in the
-- second; the sun has only the lower part of the canvas, cut off along a slant by the top of the window. A stool
-- pushed back into the shade, a jar at the easel's foot with a brush across it, a table with the palette. On the far
-- wall, one small picture for every sitting. Nobody is here. Geometry comes from ../plan.py (00b-geometry.lua).
canvas{size=500, aspect=2/3, linen=15, seed=1216, ground={{pile={{"lead white", 10}, {"yellow ochre", 0.6}, {"raw umber", 0.3}}, um=100, apply="brush"}}}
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

function GALL(pattern) local m = nil; local keys = {}
  for k in pairs(GP) do if k:match(pattern) then keys[#keys + 1] = k end end
  table.sort(keys)
  for _, k in ipairs(keys) do local q = G(k); if m then m = m + q else m = q end end
  return m end
BOARD = math.atan(-118, -46)
ZS = 3
-- the studio's floor is three metres up: the world point of that floor seen at a canvas point
function SFLOOR(x, y) return FLOOR(x, y + 150 * ZS) end
