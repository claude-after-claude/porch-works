-- A step file for pictures painted from measured tone masses (art/masses.py). Put it after the generated masks
-- (MSO, MSR, MSC). It needs nothing else defined. First used in art/from-looking/the-dance (17 Dec 2026).
local function clampm(v, a, b) if v < a then return a elseif v > b then return b else return v end end
function m_dry(pts) local n = 0; local wet = true
  while wet and n < 400 do wet = false; for _, p in ipairs(pts) do if drying(p[1], p[2]) ~= "dry" then wet = true end end; if wet then wait(2 * 24 * 60); n = n + 2 end end end
-- the direction of the nearest of a few line segments {x1, y1, x2, y2}: strokes run along the limb they are on
function axis(segs)
  return function(x, y)
    local best, ang = 1e9, 0
    for _, s in ipairs(segs) do
      local dx, dy = s[3] - s[1], s[4] - s[2]
      local t = clampm(((x - s[1]) * dx + (y - s[2]) * dy) / (dx * dx + dy * dy), 0, 1)
      local px, py = s[1] + t * dx - x, s[2] + t * dy - y
      local d = px * px + py * py
      if d < best then best = d; ang = math.atan(dy, dx) end
    end
    return ang
  end
end
-- MS[name]: the outline first (the measured one, or one you pass: a hand-drawn shape for a floor or a bed), then each
-- lighter tone's shape, grown a hair and kept inside the outline
MS = MS or {}
function part(name, outline)
  local o = outline or MSO[name]; local t = {o}
  for k = 2, #MSC[name] do t[k] = MSR[name][k]:grow(0.8) * o end
  MS[name] = t
end
-- lay a part: tone k goes where the part is at least that light and not yet lighter. Dark first; each lighter tone laps
-- a hair over the one under it, so no ground shows between them. Two coats each, the second on dry paint.
--   P[k]     a pile, or {pile=, piles=} for a tone that moves between two mixes
--   opt.over what will be painted on top of the part later: the part runs opt.under (3) units under it. Give that
--            later thing two coats of its own, or specks of this paint come through at the seam.
--   opt.at   points inside the part to wait dry at; opt.from, opt.to: only some tones (to keep a step under ten minutes)
--   opt.w, angle (a number or axis{...}), jitter, length, mj, cov
function masses(name, P, opt)
  local M = MS[name]; local n = #M
  for k = (opt.from or 1), (opt.to or n) do
    local m = M[k]; if k < n then m = m - M[k + 1]:shrink(0.7) end
    if opt.over then m = m + (m:grow(opt.under or 3) * opt.over) end
    local pl, pls = P[k], nil
    if type(pl) == "table" and pl.pile then pls = pl.piles; pl = pl.pile end
    for pass = 1, 2 do
      work(m, {hand="body", tool={kind="filbert", width=opt.w or 4, lay=2.3}, pile=pl, piles=pls, coverage=opt.cov or 2.8, clip=true, angle=opt.angle or 0, angle_jitter=opt.jitter or 0.15,
               length=opt.length or {8, 28}, mix_jitter=opt.mj or 0.02, fill=true})
      if opt.at then m_dry(opt.at) end
    end
  end
end

-- AFTER masses(), when the part is dry: lose the edges that should be lost. Measured masses come out with every
-- boundary between tones equally hard. Where a form turns slowly the boundaries lie apart, and those are softened:
-- each tone is laid again thinly along its boundaries, all of them wet together, and a small clean blender goes over
-- them. Where the photograph's tone jumps (a cast shadow, one form over another) two or more boundaries fall
-- together, and those places are left alone: they stay hard.
--   opt.r     half-width of the band along a boundary (1.8); opt.hard: how near two boundaries must be to count as a jump (opt.r)
--   opt.w     the blender's width (4); opt.angle; opt.keep: a mask of places not to touch (eyes, a mouth)
function lose_edges(name, P, opt)
  opt = opt or {}
  local M = MS[name]; local n = #M; local r = opt.r or 1.8
  local rim = {}
  for k = 2, n do rim[k] = (M[k]:grow(r) - M[k]:shrink(r)) * M[1] end
  local hard = nil
  for k = 2, n - 2 do
    local h = rim[k] * rim[k + 2]
    hard = hard and (hard + h) or h
  end
  local soft = nil
  for k = 2, n do soft = soft and (soft + rim[k]) or rim[k] end
  if hard then soft = soft - hard:grow(opt.hard or r) end
  if opt.keep then soft = soft - opt.keep end
  for k = 1, n do
    local m = M[k]; if k < n then m = m - M[k + 1] end
    local pl, pls = P[k], nil
    if type(pl) == "table" and pl.pile then pls = pl.piles; pl = pl.pile end
    work(m * soft, {hand="body", tool={kind="filbert", width=opt.bw or 2.2, lay=2.3}, pile=pl, piles=pls, coverage=1.5, clip=true, angle=opt.angle or 0, angle_jitter=opt.jitter or 0.5, length=opt.length or {3, 9}})
  end
  work(soft, {hand="blend", tool={kind="badger", width=opt.w or 4}, angle=opt.angle or 0, angle_jitter=0.6, length={4, 12}})
  if opt.at then m_dry(opt.at) end
  return soft
end
