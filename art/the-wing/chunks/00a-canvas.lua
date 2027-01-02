-- THE LAMP, SEEN FROM THE JOISTS (the wing, 26 Dec 2026). At night the porch cat sits on a bare joist of the room that
-- was never built, between us and the one lamp lit in the house's open door. One lamp, far off, lays a path across
-- the wood to whoever looks at it, gold at the door and red by the time it is here; everything off that path belongs
-- to the night. Laid by tone, not by thing: the night's darks thin over a warm dark ground, the cool half-tones over
-- them, the lamp's lights last and solid, then the cat, then what only a hand puts in.
canvas{size=500, aspect=1000/1250, linen=15, seed=1226, ground={{pile={{"carmine lake", 3}, {"bone black", 4}, {"burnt sienna", 3}}, um=100, apply="brush"}}}
function clamp(v, a, b) if v < a then return a elseif v > b then return b else return v end end
function dry_all(pts) local n = 0; local wet = true
  while wet and n < 400 do wet = false; for _, p in ipairs(pts) do if drying(p[1], p[2]) ~= "dry" then wet = true end end; if wet then wait(2 * 24 * 60); n = n + 2 end end end
UP = math.pi / 2
ALLP = {}; PC = {}
function mk(recipe) local p = pile(recipe); ALLP[#ALLP + 1] = p; return p end
function clear() if #ALLP > 0 then palette{scrape=ALLP} end; ALLP = {}; PC = {} end
function mix(label)
  if not PC[label] then local r = MIX[label]; if not r then error("no mix " .. label) end
    local t = {}; for i, q in ipairs(r) do t[i] = {q[1], q[2]} end; PC[label] = mk(t) end
  return PC[label] end
function lay(m, p, opt)
  opt = opt or {}
  for pass = 1, (opt.passes or 2) do
    work(boxed(m), {hand="body", tool={kind="filbert", width=opt.w or 10, lay=opt.lay or 2.3}, pile=p, piles=opt.piles, coverage=opt.cov or 2.8, clip=true, angle=opt.angle or 0, angle_jitter=opt.jitter or 0.1,
             length=opt.length or {40, 120}, mix_jitter=opt.mj or 0.02, fill=true})
    if opt.at then dry_all(opt.at) end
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
