-- which mix, and which way the strokes run, at a place (fields from build.py)
function gidx(G, x, y)
  local row = G.rows[math.floor((y - G.y0) / G.d) + 1]; if not row then return -1 end
  local b = row:byte(math.floor((x - G.x0) / G.d) + 1); if not b then return -1 end
  return b - 97
end
function group_mixes(g) local t = {}; for k = 0, g.K - 1 do t[k + 1] = mix(string.format("%s%02d", g.tag, k)) end; g.P = t end
function group_piles(g, G)
  local t = {}
  for k = 0, g.K - 1 do t[#t + 1] = {g.P[k + 1], function(x, y) return (gidx(G, x, y) == k) and 1 or 0.001 end} end
  return t
end
SHANK_B_AXIS = math.atan(268, -222)     -- the striding shank, hem to heel
function default_flow(x, y)
  if x > 640 then return 0.0 end                               -- the tortoise: along it
  if y < 365 then return UP end                                -- feathers hang
  if y > 535 then return 0.0 end                               -- toes lie along the ground
  if x < 380 then return SHANK_B_AXIS end
  return UP
end
function FLOW(x, y)
  local j, i = math.floor(y / F.ang.d) + 1, math.floor(x / F.ang.d) + 1
  local r = F.coh.rows[j]; local c = r and r[i] or 0
  if c < 0.14 then return default_flow(x, y) end
  return F.ang.rows[j][i]
end
BLACKM = poly(F.o_black[1]); BUFFM = poly(F.o_buff[1])
SHB = poly(F.o_shank_b[1]); SHF = poly(F.o_shank_f[1])
SHELLM = poly(F.o_shell[1]); SKINM = poly(F.o_skin[1])
SHANK_AT = {{225, 430}, {150, 560}, {500, 440}, {470, 560}, {290, 340}}
PLUME_AT = {{300, 100}, {325, 250}, {510, 100}, {500, 300}, {260, 40}, {560, 40}}
TORT_AT = {{700, 480}, {790, 500}, {900, 500}, {650, 570}, {760, 600}, {940, 520}}
function FLOW2(x, y)
  local j, i = math.floor(y / F.ang2.d) + 1, math.floor(x / F.ang2.d) + 1
  local r = F.coh2.rows[j]; local c = r and r[i] or 0
  if c < 0.2 then return FLOW(x, y) end
  return F.ang2.rows[j][i]
end
function fur(m, g, G, o)
  work(m, {hand="body", tool={kind=o.kind or "filbert", width=o.w, lay=2.3}, pile=g.P[math.ceil(g.K / 2)], piles=group_piles(g, G), coverage=o.cov or 2.8, clip=(o.clip ~= false),
           angle=o.flow or FLOW, angle_jitter=o.jitter or 0.16, length=o.length, mix_jitter=0.02, fill=true})
  dry_all(o.at)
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
