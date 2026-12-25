-- muse-spark's TWO CHAIRS AT DUSK, ONE WARM (words.txt). The blue hour on an open porch: the glow has gone down
-- behind the trees and what light there is comes from the whole sky. The dew has come down on everything that has
-- cooled, and every top that faces up has gone pale with it: the boards, the rails of the chairs, one cushion. The
-- other cushion was sat on for ten minutes. It is still dry, so it is the one thing that has not gone pale.
-- I stand at the porch's end and look along the house wall, down at the two chairs. geom.py writes 00b.
canvas{size=500, aspect=0.8, linen=15, seed=1213, ground={{pile={{"lead white", 6}, {"raw umber", 1.0}, {"cobalt blue", 0.12}, {"bone black", 0.3}}, um=100, apply="brush"}}}
function clamp(v, a, b) if v < a then return a elseif v > b then return b else return v end end
function smooth(t) t = clamp(t, 0, 1); return t * t * (3 - 2 * t) end
function dry_all(pts) local n = 0; local wet = true
  while wet and n < 400 do wet = false; for _, p in ipairs(pts) do if drying(p[1], p[2]) ~= "dry" then wet = true end end; if wet then wait(2 * 24 * 60); n = n + 2 end end end
function lay(m, p, opt) opt = opt or {}
  for pass = 1, (opt.passes or 1) do
    work(m, {hand="body", tool={kind="filbert", width=opt.w or 8, lay=2.3}, pile=p, piles=opt.piles, coverage=opt.cov or 2.8, clip=true, angle=opt.angle or 0, angle_jitter=opt.jitter or 0.1, length=opt.length or {30, 90}, mix_jitter=opt.mj or 0.03, fill=true})
    if opt.at then dry_all(opt.at) end
  end
end
-- three piles for one surface, dark, middle and light: their weights at a tone 0..1
function W3(t) return math.max(0.004, clamp((0.5 - t) / 0.5, 0, 1)), math.max(0.004, 1 - math.abs(t - 0.5) / 0.5), math.max(0.004, clamp((t - 0.5) / 0.5, 0, 1)) end
function piles3(D, M, L, tone_at)
  return {{D, function(x, y) local d = W3(tone_at(x, y)); return d end},
          {M, function(x, y) local _, m = W3(tone_at(x, y)); return m end},
          {L, function(x, y) local _, _, l = W3(tone_at(x, y)); return l end}}
end
UP = math.pi / 2
