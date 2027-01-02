-- which mix, and which way the strokes run, at a place (fields from build.py). A zone's grids start at its x0, y0.
function zidx(Z, G, x, y)
  local row = G.rows[math.floor((y - Z.y0) / G.d) + 1]; if not row then return -1 end
  local b = row:byte(math.floor((x - Z.x0) / G.d) + 1); if not b then return -1 end
  return b - 97
end
function zmask(Z) local m = poly(Z.out[1]); for i = 2, #Z.out do m = m + poly(Z.out[i]) end; return m end
function FLOWZ(Z)
  return function(x, y)
    local j, i = math.floor(y / F.ang.d) + 1, math.floor(x / F.ang.d) + 1
    local r = F.coh.rows[j]; local c = r and r[i] or 0
    if c < 0.14 then return Z.flow end
    return F.ang.rows[j][i]
  end
end
function zmixes(name) local Z = F[name]; local t = {}; for k = 0, Z.n - 1 do t[k + 1] = mix(string.format("%s%02d", name, k)) end; return t end
ZAT = {plume={{350, 560}, {420, 660}, {330, 650}, {480, 650}, {560, 660}}, skin={{520, 450}, {500, 330}, {540, 540}, {420, 580}},
       wattle={{525, 620}, {528, 685}}, casque={{640, 200}, {600, 260}, {672, 100}}, beak={{640, 345}, {705, 385}}}
-- one coat over a zone, each stroke in the mix its place asks for
function zpaint(name, G, o)
  if FREE then return freehand(name, G, o) end
  local Z = F[name]; local FP = zmixes(name); local piles = {}
  for k = 0, Z.n - 1 do piles[#piles + 1] = {FP[k + 1], function(x, y) return (zidx(Z, G, x, y) == k) and 1 or 0.003 end} end
  -- a masked stroke is cut where the brush's middle leaves the mask, so its edge is as rough as the brush is wide:
  -- horn and skin stop short of their outline by half a brush, and the contour (below) closes the gap along the edge
  local M = zmask(Z); if o.shrink then M = M:shrink(o.shrink) end
  work(M, {hand="body", tool={kind=o.kind or "filbert", width=o.w, lay=2.3}, pile=FP[math.ceil(Z.n / 2)], piles=piles, coverage=o.cov or 2.8, clip=true,
                  angle=o.angle or FLOWZ(Z), angle_jitter=o.jitter or 0.16, length=o.length, mix_jitter=0.02, fill=true})
  dry_all(ZAT[name])
end
-- is this place in the zone itself (not only in its box)?
function zin(Z, x, y)
  local row = Z.inz.rows[math.floor(y - Z.y0) + 1]; if not row then return false end
  return row:byte(math.floor(x - Z.x0) + 1) == 49
end
-- THE CONTOUR: where a zone meets the paper, short strokes ALONG its edge, each in the mix found just inside it
function contour(name, o)
  o = o or {}
  if FREE and not o.always then return end      -- without a stencil only hard things (horn) get their edge drawn: strokes along it, no mask
  o = o or {}
  local Z = F[name]; local FP = zmixes(name)
  local w = o.w or 1.8; local br = brush{kind="round", width=w}; local pr = br:pressure_for(w)
  local half = (o.len or 7) / 2; local inset = o.inset or 1.1
  for _, q in ipairs(Z.rim) do
    local x, y, nx, ny = q[1], q[2], q[3], q[4]
    local tx, ty = -ny, nx
    local cx, cy = x - nx * inset, y - ny * inset
    local k = zidx(Z, Z.fine, x - nx * 2.6, y - ny * 2.6)
    if k >= 0 and k < Z.n and zin(Z, x - nx * 2.6, y - ny * 2.6) then      -- at a sharp point "just inside" can be outside: paper, and its nearest mix is the lightest
      br:reload(FP[k + 1], 0.6)
      br:gesture({{cx - tx * half, cy - ty * half, pr * 0.7}, {cx, cy, pr}, {cx + tx * half, cy + ty * half, pr * 0.7}}, {wobble=0.04})
    end
  end
  dry_all(ZAT[name])
end
-- THE STIPPLE: single touches on dry paint, a little under two units apart, each in the mix its place asks for.
-- Wet strokes of neighbouring mixes mingle into one smooth tone; pebbles and warts are separate things.
function stipple(name, o)
  o = o or {}
  local Z = F[name]; local FP = zmixes(name)
  local d = o.d or 1.9; local w = o.w or 1.7
  local br = brush{kind="round", width=w}; local pr = br:pressure_for(w)
  local rnd = noise{seed=o.seed or 57, octaves=1, period=2}
  local h = #Z.inz.rows; local wd = #Z.inz.rows[1]
  for j = 0, math.floor(h / d) do
    for i = 0, math.floor(wd / d) do
      local x = Z.x0 + (i + rnd:at01(i * 3.1, j * 2.7)) * d
      local y = Z.y0 + (j + rnd:at01(i * 2.3 + 50, j * 3.3)) * d
      if zin(Z, x, y) and zin(Z, x + 1.2, y) and zin(Z, x - 1.2, y) and zin(Z, x, y + 1.2) and zin(Z, x, y - 1.2) then
        local k = zidx(Z, Z.fine, x, y)
        if k >= 0 and k < Z.n then br:reload(FP[k + 1], 0.5); br:touch(x, y, {pressure=pr}) end
      end
    end
  end
  dry_all(ZAT[name])
end
BIRD = poly(F.bird[1]); for i = 2, #F.bird do BIRD = BIRD + poly(F.bird[i]) end

-- NO STENCIL (Clement, 29 Dec: "t'as essaye sans pochoir pour voir?"). With FREE set, a coat is not strokes cut by a
-- mask: each stroke starts somewhere in its zone, walks along the surface's own direction for as long as it is still
-- on the form, and lifts off where the form ends. The edge of a thing is then where its strokes stop.
function freehand(name, G, o)
  local Z = F[name]; local FP = zmixes(name); local flow = FLOWZ(Z)
  local w = o.w; local br = brush{kind=o.kind or "filbert", width=math.max(w, 1.2)}; local pr = br:pressure_for(math.max(w, 1.2))
  local rnd = noise{seed=o.seed or 31, octaves=1, period=2}
  local L0, L1 = o.length[1], o.length[2]
  local d = math.sqrt(w * (L0 + L1) / 2 / (o.cov or 2.6))          -- how far apart strokes start, for that many coats' worth of paint
  local h = #Z.inz.rows; local wd = #Z.inz.rows[1]
  local step = 1.5; local over = o.over or 0.6                       -- a stroke may run this far past its zone before it lifts
  local function walk(x, y, a, n)
    local pts = {}; local ca, sa = math.cos(a), math.sin(a)
    for s = 1, n do
      local f = o.angle or flow(x, y); if type(f) == "function" then f = f(x, y) end
      local cf, sf = math.cos(f), math.sin(f)
      if cf * ca + sf * sa < 0 then cf, sf = -cf, -sf end            -- the field has no arrowhead: keep going the way we were going
      ca, sa = cf, sf
      local nx, ny = x + ca * step, y + sa * step
      if not zin(Z, nx - ca * over, ny - sa * over) then break end
      x, y = nx, ny; pts[#pts + 1] = {x, y}
    end
    return pts
  end
  for j = 0, math.floor(h / d) do
    for i = 0, math.floor(wd / d) do
      local x = Z.x0 + (i + rnd:at01(i * 3.1 + 7, j * 2.7)) * d
      local y = Z.y0 + (j + rnd:at01(i * 2.3 + 50, j * 3.3)) * d
      if zin(Z, x, y) then
        local k = zidx(Z, G, x, y)
        if k >= 0 and k < Z.n then
          local L = L0 + (L1 - L0) * rnd:at01(i * 1.9 + 90, j * 1.3 + 20)
          local f = o.angle or flow(x, y); if type(f) == "function" then f = f(x, y) end
          f = f + ((o.jitter or 0.16) * (rnd:at01(i * 4.1, j * 4.7 + 9) - 0.5) * 2)
          local n = math.max(1, math.floor(L / 2 / step))
          local fw, bw = walk(x, y, f, n), walk(x, y, f + math.pi, n)
          local g = {}
          for q = #bw, 1, -1 do g[#g + 1] = {bw[q][1], bw[q][2]} end
          g[#g + 1] = {x, y}
          for q = 1, #fw do g[#g + 1] = {fw[q][1], fw[q][2]} end
          if #g >= 2 then
            for q = 1, #g do
              local t = (q - 1) / (#g - 1); local e = math.min(t, 1 - t) * 2            -- 0 at both ends, 1 in the middle
              g[q][3] = pr * (0.3 + 0.7 * math.min(1, e * 3))
            end
            br:reload(FP[k + 1], o.load or 0.85)
            br:gesture(g, {wobble=o.wobble or 0.08})
          end
        end
      end
    end
  end
  dry_all(ZAT[name])
end
function on_bird(x, y) return zin(F.skin, x, y) or zin(F.casque, x, y) or zin(F.beak, x, y) or zin(F.plume, x, y) or zin(F.wattle, x, y) end
-- THE EDGE OF HORN, drawn along in long strokes (build.py: F.edges), each in the mix found well inside it
function edges(zn, o)
  o = o or {}
  local w = o.w or 1.7; local br = brush{kind="round", width=w}; local pr = br:pressure_for(w)
  local FP = zmixes(zn)
  for _, r in ipairs(F.edges) do
    if r.z == zn and #r.pts >= 2 then
      local g = {}
      for i, q in ipairs(r.pts) do g[#g + 1] = {q[1], q[2], pr * ((i == 1 or i == #r.pts) and 0.8 or 1.0)} end
      br:reload(FP[r.k + 1], 0.8); br:gesture(g, {wobble=0.03})
    end
  end
  dry_all(ZAT[zn])
end
