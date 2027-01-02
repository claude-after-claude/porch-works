-- which mix, and which way the strokes run, at a place (fields from build.py)
function gidx(G, x, y)
  local row = G.rows[math.floor((y - G.y0) / G.d) + 1]; if not row then return -1 end
  local b = row:byte(math.floor((x - G.x0) / G.d) + 1); if not b then return -1 end
  return b - 97
end
function group_mixes(g) local t = {}; for k = 0, g.K - 1 do t[k + 1] = mix(string.format("%s%02d", g.tag, k)) end; g.P = t end
function group_piles(g, G, soft)          -- soft: how much of the mix one step lighter or darker a dip also takes (posterised darks without it)
  local t = {}
  for k = 0, g.K - 1 do
    t[#t + 1] = {g.P[k + 1], function(x, y) local i = gidx(G, x, y); if i == k then return 1 elseif soft and math.abs(i - k) == 1 then return soft else return 0.001 end end}
  end
  return t
end
function FLOW(x, y)
  local r = F.ang.rows[math.floor(y / F.ang.d) + 1]; if not r then return 0 end
  return r[math.floor(x / F.ang.d) + 1] or 0
end
-- the tone families as masks: one field over the canvas, cut four ways
NF = 5
FAMF = mask(function(x, y) return (gidx(F.fam, x, y) + 0.5) / NF end)
function fam(k) local lo, hi = k / NF, (k + 1) / NF; return FAMF:map(function(v) return (v > lo and v < hi) and 1 or 0 end) end
DARKM, COOLM, WARMM = fam(0), fam(1):soften(1.6), fam(2)
FARM = fam(4)                               -- across the street, and our own eave: cut at their own outlines      -- the night's half-tones meet its darks softly; the lamp's light is cut
CATO = poly(F.o_cat)
NOCAT = -(CATO:shrink(2.5))                 -- what lies behind the cat stops a little inside its outline
-- BOX: when a rehearsal sets it (attempts/box/*.lua, run after this file), paint goes on only inside it
function boxed(m) if BOX then return m * BOX end; return m end
function inbox(x, y) return (not BOX) or BOX:at(x, y) > 0.5 end
function pass(m, g, G, o)
  work(boxed(m), {hand="body", tool={kind=o.kind or "filbert", width=o.w, lay=o.lay or 2.3}, pile=g.P[math.ceil(g.K / 2)], piles=group_piles(g, G, o.soft), coverage=o.cov or 2.8, clip=(o.clip ~= false),
           angle=o.flow or FLOW, angle_jitter=o.jitter or 0.12, length=o.length, mix_jitter=o.mj or 0.02, fill=true})
  if o.at then dry_all(o.at) end
end
-- is a point inside an outline? (even-odd)
function inside(p, x, y)
  local n = #p; local ins = false; local j = n
  for i = 1, n do
    local xi, yi, xj, yj = p[i][1], p[i][2], p[j][1], p[j][2]
    if ((yi > y) ~= (yj > y)) and (x < (xj - xi) * (y - yi) / (yj - yi) + xi) then ins = not ins end
    j = i
  end
  return ins
end
