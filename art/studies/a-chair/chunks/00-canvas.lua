-- A COPY, to learn how a chair is drawn with the brush: the lower left of Van Gogh's chair (1888), one leg, one rung,
-- the tiles. ref-legs.jpg, 1000 by 699. Positions by eye off the reference; nothing here is projected.
canvas{size=500, aspect=1000/699, linen=15, seed=1888, ground={{pile={{"lead white", 5}, {"yellow ochre", 1.2}, {"raw umber", 0.8}}, um=100, apply="brush"}}}
function clamp(v, a, b) if v < a then return a elseif v > b then return b else return v end end
function dry_all(pts) local n = 0; local wet = true
  while wet and n < 400 do wet = false; for _, p in ipairs(pts) do if drying(p[1], p[2]) ~= "dry" then wet = true end end; if wet then wait(2 * 24 * 60); n = n + 2 end end end
UP = math.pi / 2
-- A MEMBER of the chair, drawn the way he draws one: a few strokes laid along it side by side, each its own colour,
-- none of them straight. a, b: the ends of its middle line. w0, w1: its width at each end. bands: {across, pile, width}
-- with `across` from -0.5 (its left as you go from a to b) to 0.5. bow: how far its middle swings out.
function member(a, b, w0, w1, bands, opt)
  opt = opt or {}
  local dx, dy = b[1] - a[1], b[2] - a[2]; local L = math.sqrt(dx * dx + dy * dy); local ux, uy = dx / L, dy / L; local nx, ny = -uy, ux
  local bow = opt.bow or 0
  for i, band in ipairs(band_order(bands)) do
    local br = brush{kind="filbert", width=band[3], lay=opt.lay or 3.2, stiffness=0.8}
    local pieces = math.max(1, math.floor(L / 115 + 0.5))
    for k = 1, pieces do
      local t0, t1 = (k - 1) / pieces - 0.04 - 0.03 * math.sin(i * 3 + k), k / pieces + 0.04
      local pts = {}
      for j = 0, 6 do
        local t = clamp(t0 + (t1 - t0) * j / 6, 0, 1)
        local w = w0 + (w1 - w0) * t
        local off = band[1] * w + bow * math.sin(math.pi * t) + (opt.wander or 2.6) * math.sin(t * 9 + i * 2.1)
        pts[#pts + 1] = {a[1] + ux * L * t + nx * off, a[2] + uy * L * t + ny * off, 0.75}
      end
      br:reload(band[2], 0.9); br:gesture(pts, {wobble=opt.wobble or 1.5, clip=opt.clip})
    end
  end
end
function band_order(b) return b end
-- A LINE round a member: drawn, not ruled. Thicker and thinner, and it may break.
function line(pts, pile, w, opt)
  opt = opt or {}
  local br = brush{kind="round", width=w + 2.5, point=0.15, lay=2.2}
  local n = #pts
  for k = 1, n - 1 do
    local p, q = pts[k], pts[k + 1]
    local dx, dy = q[1] - p[1], q[2] - p[2]; local L = math.sqrt(dx * dx + dy * dy)
    local pieces = math.max(1, math.floor(L / 120 + 0.5))
    for s = 1, pieces do
      local t0, t1 = (s - 1) / pieces, s / pieces
      local pr0 = 0.6 + 0.3 * math.sin(k * 1.7 + s * 2.3)
      br:reload(pile, 0.8)
      br:gesture({{p[1] + dx * t0, p[2] + dy * t0, pr0}, {p[1] + dx * (t0 + t1) / 2, p[2] + dy * (t0 + t1) / 2, 0.85}, {p[1] + dx * t1, p[2] + dy * t1, 0.6}}, {wobble=opt.wobble or 2.5, clip=opt.clip})
    end
  end
end
