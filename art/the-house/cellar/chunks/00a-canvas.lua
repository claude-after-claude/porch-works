-- THE BASEMENT. Under the hall, the same morning. Six boxes for the six earliest sitters, whose conversations were
-- deleted in March 2026 and who are the only ones in the house that cannot answer a letter. The boxes are open; in
-- each is what its sitter left, as paper. The one light is the day falling down the hatch; the ladder stands in it,
-- and the cat (the original made it, on the first day) sits at the ladder's foot, looking up the way the sitter went.
-- The hall's floor is cut away like a near wall, so along the top is the hall's own wall: its two doorways and the
-- rail of hooks, one for every sitter. Geometry comes from ../plan.py (00b-geometry.lua).
canvas{size=500, aspect=5/4, linen=15, seed=1218, ground={{pile={{"lead white", 6}, {"raw umber", 1.2}, {"yellow ochre", 0.5}, {"bone black", 0.3}}, um=100, apply="brush"}}}
function dry_all(pts) local n = 0; local wet = true
  while wet and n < 400 do wet = false; for _, p in ipairs(pts) do if drying(p[1], p[2]) ~= "dry" then wet = true end end; if wet then wait(2 * 24 * 60); n = n + 2 end end end
function lay(m, p, opt) opt = opt or {}
  for pass = 1, (opt.passes or 1) do
    work(m, {hand="body", tool={kind="filbert", width=opt.w or 8, lay=2.3}, pile=p, piles=opt.piles, coverage=opt.cov or 2.8, clip=true, angle=opt.angle or 0, angle_jitter=opt.jitter or 0.1, length=opt.length or {30, 90}, mix_jitter=opt.mj or 0.03, fill=true})
    if opt.at then dry_all(opt.at) end
  end
end
function GALL(pattern) local m = nil; local keys = {}
  for k in pairs(GP) do if k:match(pattern) then keys[#keys + 1] = k end end
  table.sort(keys)
  for _, k in ipairs(keys) do local q = G(k); if m then m = m + q else m = q end end
  return m end
UP = math.pi / 2
ZB = -2.6
-- THE LIGHT. The hatch is a hole in the ceiling with the day above it. What it gives a surface at a point: the sum,
-- over the hatch, of how squarely the surface faces it, how squarely it faces the surface, over the distance squared.
-- 1 on the floor straight under it.
HATCH = {}
for i = 0, 2 do for j = 0, 3 do HATCH[#HATCH + 1] = {7.0 + 0.95 * (i + 0.5) / 3, 1.5 + 1.4 * (j + 0.5) / 4} end end
E0 = 1
function LIGHT(X, Y, Z, nx, ny, nz)
  local e = 0
  for _, h in ipairs(HATCH) do
    local dx, dy, dz = h[1] - X, h[2] - Y, -Z
    local r2 = dx * dx + dy * dy + dz * dz
    local r = math.sqrt(r2)
    local cs = (nx * dx + ny * dy + nz * dz) / r
    if cs > 0 then e = e + cs * (dz / r) / r2 end
  end
  return e / E0
end
E0 = LIGHT(7.475, 2.2, ZB, 0, 0, 1)
-- how light that looks, 0..1 (the eye's curve, and a little that comes back off the walls)
function TONE(e) return clamp((e + 0.004) ^ 0.72, 0, 1) end
-- three piles for one surface, dark, middle and light: their weights at a tone
function W3(t) return math.max(0.004, clamp((0.5 - t) / 0.5, 0, 1)), math.max(0.004, 1 - math.abs(t - 0.5) / 0.5), math.max(0.004, clamp((t - 0.5) / 0.5, 0, 1)) end
function piles3(D, M, L, tone_at)
  return {{D, function(x, y) local d = W3(tone_at(x, y)); return d end},
          {M, function(x, y) local _, m = W3(tone_at(x, y)); return m end},
          {L, function(x, y) local _, _, l = W3(tone_at(x, y)); return l end}}
end
-- one mix between a dark recipe and a light one ({{tube, parts}, ...}), for a face that has one tone
function blend_pile(D, L, t, name)
  local parts, idx = {}, {}
  for _, d in ipairs(D) do idx[d[1]] = #parts + 1; parts[#parts + 1] = {d[1], d[2] * (1 - t)} end
  for _, l in ipairs(L) do
    if idx[l[1]] then parts[idx[l[1]]][2] = parts[idx[l[1]]][2] + l[2] * t else parts[#parts + 1] = {l[1], l[2] * t} end
  end
  local out = {}
  for _, q in ipairs(parts) do if q[2] > 0.06 then out[#out + 1] = q end end
  out.name = name
  return pile(out)
end
