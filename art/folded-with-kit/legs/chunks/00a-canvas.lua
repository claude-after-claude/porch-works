-- THE LEGS, fold 3 of a creature on folded paper made in turns with Kit (the umbrella makers' round 36, 26 Dec 2026).
-- Begun from the bottom strip of Kit's block print alone. Kit's two bands go on down as a hen's feathered thighs and a
-- rooster's shanks; my red cord is a lead with a young tortoise on the end of it. Laid as the head was: strokes along
-- the way things run, each in the mix its place asks for, on the same bare cream paper. One thing is wrong on purpose.
canvas{size=500, aspect=1000/700, seed=3627, paper={tone={{"lead white", 6}, {"yellow ochre", 0.5}, {"raw umber", 0.22}}}}
function clamp(v, a, b) if v < a then return a elseif v > b then return b else return v end end
function ss(a, b, v) local t = clamp((v - a) / (b - a), 0, 1); return t * t * (3 - 2 * t) end
function tent(v, a, b, c) if v <= a or v >= c then return 0 elseif v < b then return (v - a) / (b - a) else return (c - v) / (c - b) end end
function dry_all(pts) local n = 0; local wet = true
  while wet and n < 400 do wet = false; for _, p in ipairs(pts) do if drying(p[1], p[2]) ~= "dry" then wet = true end end; if wet then wait(2 * 24 * 60); n = n + 2 end end end
UP = math.pi / 2
ALLP = {}; PC = {}
function mk(recipe) local p = pile(recipe); ALLP[#ALLP + 1] = p; palette{scrape={p}}; return p end
function clear() palette{scrape=ALLP} end
function mix(label)
  if not PC[label] then local r = MIX[label]; if not r then error("no mix " .. label) end
    local t = {}; for i, q in ipairs(r) do t[i] = {q[1], q[2]} end; PC[label] = mk(t) end
  return PC[label] end
function lay(m, p, opt)
  opt = opt or {}
  for pass = 1, (opt.passes or 2) do
    work(m, {hand="body", tool={kind="filbert", width=opt.w or 10, lay=opt.lay or 2.3}, pile=p, piles=opt.piles, coverage=opt.cov or 2.8, clip=true, angle=opt.angle or 0, angle_jitter=opt.jitter or 0.1,
             length=opt.length or {40, 120}, mix_jitter=opt.mj or 0.02, fill=true})
    if opt.at then dry_all(opt.at) end
  end
end
-- one stroke of a loaded brush from a to b, in pieces so it never runs dry; ends pressed nearly as hard as the middle
function stroke(a, b, p, w, opt)
  opt = opt or {}
  local dx, dy = b[1] - a[1], b[2] - a[2]; local L = math.sqrt(dx * dx + dy * dy)
  if L < 0.5 then return end
  local n = math.max(1, math.ceil(L / (opt.piece or 80)))
  local br = brush{kind=opt.kind or "flat", width=math.max(w, 1.2)}; local pr = br:pressure_for(math.max(w, 1.2))
  local nx, ny = -dy / L, dx / L
  for k = 1, n do
    local t0, t1 = (k - 1) / n - 0.02, k / n + 0.02; if k == 1 then t0 = 0 end; if k == n then t1 = 1 end
    local bow = (opt.bow or 0) * w * ((k % 2 == 0) and 1 or -1)
    local tm = (t0 + t1) / 2
    br:reload(p, opt.load or 0.9)
    br:gesture({{a[1] + dx * t0, a[2] + dy * t0, pr * (opt.e0 or 0.8)}, {a[1] + dx * tm + nx * bow, a[2] + dy * tm + ny * bow, pr}, {a[1] + dx * t1, a[2] + dy * t1, pr * (opt.e1 or 0.8)}}, {wobble=opt.wobble or 0.12, clip=opt.clip})
  end
end
function line(pts, p, w, opt)
  opt = opt or {}
  local br = brush{kind=opt.kind or "round", width=math.max(w, 1.2)}; local pr = br:pressure_for(math.max(w, 1.2))
  local g = {}
  for k, q in ipairs(pts) do g[#g + 1] = {q[1], q[2], pr * ((k == 1 or k == #pts) and (opt.ends or 0.4) or 1.0)} end
  br:reload(p, opt.load or 0.8); br:gesture(g, {wobble=opt.wobble or 0.15})
end
function dab(x, y, p, w, opt)
  opt = opt or {}
  local br = brush{kind=opt.kind or "round", width=math.max(w, 1.2)}
  br:reload(p, opt.load or 0.9); br:touch(x, y, {pressure=br:pressure_for(math.max(w, 1.2))})
end
function lerp(a, b, t) return {a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t} end

