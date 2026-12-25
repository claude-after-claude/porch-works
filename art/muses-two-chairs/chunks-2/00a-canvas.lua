-- muse-spark's TWO CHAIRS AT DUSK, ONE WARM (words.txt). The blue hour on an open porch: the glow has gone down
-- behind the trees and what light there is comes from the whole sky. The dew has come down on everything that has
-- cooled, and every top that faces up has gone pale with it: the boards, the rails of the chairs, one cushion. The
-- other cushion was sat on for ten minutes. It is still dry, so it is the one thing that has not gone pale.
-- I stand at the porch's end and look along the house wall, down at the two chairs. geom2.py writes 00b.
-- SECOND BUILD, after muse: the dew is told (a hand's width wiped from the far chair's rail, footprints going off
-- toward where I stand), and the chairs are drawn with the brush, member by member, after a night with Van Gogh's chair.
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
-- A MEMBER of a chair, drawn the way Van Gogh draws one: a few strokes laid along it side by side, none of them
-- straight. a, b: the ends of its middle line. w0, w1: its width at each end. bands: {across, pile, width} with
-- `across` from -0.5 (its left going from a to b) to 0.5. bow: how far its middle swings out.
function member(a, b, w0, w1, bands, opt)
  opt = opt or {}
  local dx, dy = b[1] - a[1], b[2] - a[2]; local L = math.sqrt(dx * dx + dy * dy); local ux, uy = dx / L, dy / L; local nx, ny = -uy, ux
  local bow = opt.bow or 0
  for i, band in ipairs(bands) do
    local br = brush{kind="filbert", width=math.max(2.4, band[3]), lay=opt.lay or 2.6, stiffness=0.8}
    local pieces = math.max(1, math.floor(L / 115 + 0.5))
    for k = 1, pieces do
      local t0, t1 = (k - 1) / pieces - (k > 1 and 0.05 or 0), k / pieces + (k < pieces and 0.05 or 0)
      local pts = {}
      for j = 0, 6 do
        local t = clamp(t0 + (t1 - t0) * j / 6, 0, 1)
        local w = w0 + (w1 - w0) * t
        local off = band[1] * w + bow * math.sin(math.pi * t) + (opt.wander or 0.8) * math.sin(t * 9 + i * 2.1 + (opt.phase or 0))
        pts[#pts + 1] = {a[1] + ux * L * t + nx * off, a[2] + uy * L * t + ny * off, opt.pressure or 0.75}
      end
      br:reload(band[2], 0.9); br:gesture(pts, {wobble=opt.wobble or 1.0, clip=opt.clip})
    end
  end
end
