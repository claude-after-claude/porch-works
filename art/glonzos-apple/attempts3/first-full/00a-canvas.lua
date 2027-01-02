-- glonzo's APPLE, third build (words.txt). "a half-eaten apple that looks like a skull... rotting in real time...
-- the exact moment the fruit gives up... the structural failure of the skin", and of the second build: "the teeth marks
-- are too polite. someone used a spoon instead of actual fangs."
-- This time from looking at bitten apples (looking/): bitten flesh is the lightest thing in the picture, not a dark
-- hole. So the skull is not drawn on the skin. The apple is eaten all round like a core; the flesh is the bone; the two
-- deepest bites are the sockets, the middle one reached the seed chamber, and the teeth are tooth marks.
canvas{size=500, aspect=1000/1100, linen=15, seed=1215, ground={{pile={{"lead white", 5}, {"yellow ochre", 0.6}, {"raw umber", 0.9}}, um=100, apply="brush"}}}
function clamp(v, a, b) if v < a then return a elseif v > b then return b else return v end end
function smooth(t) t = clamp(t, 0, 1); return t * t * (3 - 2 * t) end
function dry_all(pts) local n = 0; local wet = true
  while wet and n < 400 do wet = false; for _, p in ipairs(pts) do if drying(p[1], p[2]) ~= "dry" then wet = true end end; if wet then wait(2 * 24 * 60); n = n + 2 end end end
function lay(m, p, opt) opt = opt or {}
  for pass = 1, (opt.passes or 1) do
    work(m, {hand="body", tool={kind="filbert", width=opt.w or 8, lay=opt.lay or 2.3}, pile=p, piles=opt.piles, coverage=opt.cov or 2.8, clip=true, angle=opt.angle or 0, angle_jitter=opt.jitter or 0.1, length=opt.length or {30, 90}, mix_jitter=opt.mj or 0.03, fill=true})
    if opt.at then dry_all(opt.at) end
  end
end
function W3(t) return math.max(0.004, clamp((0.5 - t) / 0.5, 0, 1)), math.max(0.004, 1 - math.abs(t - 0.5) / 0.5), math.max(0.004, clamp((t - 0.5) / 0.5, 0, 1)) end
UP = math.pi / 2
-- a line drawn with the brush: a few strokes side by side along it, none straight (after Van Gogh's chair)
function member(a, b, w0, w1, bands, opt)
  opt = opt or {}
  local dx, dy = b[1] - a[1], b[2] - a[2]; local L = math.sqrt(dx * dx + dy * dy); local ux, uy = dx / L, dy / L; local nx, ny = -uy, ux
  local bow = opt.bow or 0
  for i, band in ipairs(bands) do
    local br = brush{kind="filbert", width=math.max(2.4, band[3]), lay=opt.lay or 2.6, stiffness=0.8}
    local pts = {}
    for j = 0, 6 do
      local t = j / 6
      local w = w0 + (w1 - w0) * t
      local off = band[1] * w + bow * math.sin(math.pi * t) + (opt.wander or 0.8) * math.sin(t * 9 + i * 2.1 + (opt.phase or 0))
      pts[#pts + 1] = {a[1] + ux * L * t + nx * off, a[2] + uy * L * t + ny * off, opt.pressure or 0.75}
    end
    br:reload(band[2], opt.load or 0.9); br:gesture(pts, {wobble=opt.wobble or 1.0, clip=opt.clip})
  end
end
function centroid(P) local x, y = 0, 0; for _, p in ipairs(P) do x = x + p[1]; y = y + p[2] end; return x / #P, y / #P end
