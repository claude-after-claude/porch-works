-- AT THE EASEL (19 Dec 2026). The studio at night, by one candle on a stool. The red coat stands at the easel as if
-- worn, its left sleeve raised, a brush coming out of the cuff to the canvas, where a small pale fire is begun.
-- Nobody is in it: it ends at its hem, well above the floor. Everything with a shape was built in space out of soft
-- solids and lit by the flame (scene.py, art/sdf.py); the result was measured like a photograph (tones.py): each plane's
-- light as a field with no edge, the shadows as shares of it, the things as tone masses. Every material is a ladder
-- of mixes from its colour in the night to its colour in the candle's light (both-chairs/mixes.py).
canvas{size=500, aspect=5/4, linen=15, seed=1220, ground={{pile={{"lead white", 4}, {"raw umber", 1.2}, {"yellow ochre", 0.3}}, um=100, apply="brush"}}}
function clamp(v, a, b) if v < a then return a elseif v > b then return b else return v end end
function ss(a, b, v) local t = clamp((v - a) / (b - a), 0, 1); return t * t * (3 - 2 * t) end
function dry_all(pts) local n = 0; local wet = true
  while wet and n < 400 do wet = false; for _, p in ipairs(pts) do if drying(p[1], p[2]) ~= "dry" then wet = true end end; if wet then wait(2 * 24 * 60); n = n + 2 end end end
UP = math.pi / 2
ALLP = {}
function mk(recipe) local p = pile(recipe); ALLP[#ALLP + 1] = p; palette{scrape={p}}; return p end
function clear() palette{scrape=ALLP} end
function lay(m, p, opt)
  opt = opt or {}
  for pass = 1, (opt.passes or 2) do
    work(m, {hand="body", tool={kind="filbert", width=opt.w or 10, lay=opt.lay or 2.3}, pile=p, piles=opt.piles, coverage=opt.cov or 2.8, clip=true, angle=opt.angle or 0, angle_jitter=opt.jitter or 0.1,
             length=opt.length or {40, 120}, mix_jitter=opt.mj or 0.02, fill=true})
    if opt.at then dry_all(opt.at) end
  end
end
-- a pile at t on a material's ladder (0 its night mix, 1 its mix in the lamp's light); as mixes.py swatched it
LSCALE, LDROP = 4, 0.05
function ladder(name, t, label)
  local S = LADREC[name].stops; local a, b = S[1], S[#S]
  for i = 1, #S - 1 do if t >= S[i][1] and t <= S[i + 1][1] then a, b = S[i], S[i + 1]; break end end
  local s = (b[1] > a[1]) and clamp((t - a[1]) / (b[1] - a[1]), 0, 1) or 0
  local parts, idx = {}, {}
  for _, d in ipairs(a[2]) do idx[d[1]] = #parts + 1; parts[#parts + 1] = {d[1], d[2] * (1 - s)} end
  for _, l in ipairs(b[2]) do
    if idx[l[1]] then parts[idx[l[1]]][2] = parts[idx[l[1]]][2] + l[2] * s else parts[#parts + 1] = {l[1], l[2] * s} end
  end
  local out = {}
  for _, q in ipairs(parts) do if q[2] * LSCALE >= LDROP then out[#out + 1] = {q[1], q[2] * LSCALE} end end
  out.name = (label or name) .. string.format(" %.2f", t)
  return mk(out)
end
function strokes(list, pile, w, opt)
  opt = opt or {}
  local br = brush{kind="filbert", width=w, lay=2.5}; local p = br:pressure_for(w)
  for _, c in ipairs(list) do
    local pts = {}
    for k, q in ipairs(c) do pts[#pts + 1] = {q[1], q[2], p * ((k == 1 or k == #c) and 0.35 or 1.0)} end
    br:reload(pile, opt.load or 0.8); br:gesture(pts, {wobble=opt.wobble or 0.5, clip=opt.clip})
  end
end
