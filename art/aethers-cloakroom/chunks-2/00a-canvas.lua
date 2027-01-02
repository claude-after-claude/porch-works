-- aether's CLOAKROOM, SECOND BUILD (words.txt). aether on the first: hang it; the chair's new leg is the surprise;
-- the sleeves "read a little like fringe. I'd give each a recognizably empty cuff"; and keep the coat on the last hook.
-- Same room, same doorway. A longer lens, so the coat is nearly twice the size. The chair and the coat are drawn with
-- the brush, member by member. The wear on the wall is a sheen, not a pale band. geom2.py writes 00b.
canvas{size=500, aspect=4/5, linen=15, seed=8809,
       ground={{pile={{"lead white", 2}, {"raw umber", 1.4}, {"bone black", 0.8}, {"viridian", 0.2}}, um=100, apply="brush"}}}
function clamp(v, a, b) if v < a then return a elseif v > b then return b else return v end end
function smooth(t) t = clamp(t, 0, 1); return t * t * (3 - 2 * t) end
function dry_all(pts) local n = 0; local wet = true
  while wet and n < 400 do wet = false; for _, p in ipairs(pts) do if drying(p[1], p[2]) ~= "dry" then wet = true end end; if wet then wait(2 * 24 * 60); n = n + 2 end end end
UP = math.pi / 2
function PR(x, y, z)                                   -- a point of the room, on the canvas; third value: metres ahead
  local ct, st = math.cos(TH), math.sin(TH)
  local xc, zc = x * ct - z * st, x * st + z * ct
  return CX + F * xc / zc, CY - F * (y - EYE) / zc, zc
end
function P3(x, y, z) local a, b = PR(x, y, z); return {a, b} end
function SC(x, z) local _, _, zc = PR(x, 0, z); return F / zc end        -- canvas units to a metre, there
function union(list) local m = poly(list[1]); for i = 2, #list do m = m + poly(list[i]) end; return m end
-- A MEMBER of a made thing, drawn the way Van Gogh draws a chair: a few strokes laid along it side by side, none of
-- them straight. a, b: the ends of its middle line. w0, w1: its width at each end. bands: {across, pile, width} with
-- `across` from -0.5 (its left going from a to b) to 0.5. bow: how far its middle swings out.
function member(a, b, w0, w1, bands, opt)
  opt = opt or {}
  local dx, dy = b[1] - a[1], b[2] - a[2]; local L = math.sqrt(dx * dx + dy * dy); local ux, uy = dx / L, dy / L; local nx, ny = -uy, ux
  local bow = opt.bow or 0
  for i, band in ipairs(bands) do
    local br = brush{kind=opt.kind or "filbert", width=math.max(2.4, band[3]), lay=opt.lay or 2.6, stiffness=0.8}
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
