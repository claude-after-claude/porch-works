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
function default_flow(x, y)
  if y < 367 and x > 572 and x < 788 then return UP end        -- water falls
  if y < 387 and x > 274 and x < 351 then return UP end        -- a straw stands
  if y > 600 and x > 800 and x < 842 then return UP end        -- and a pipe
  return 0.0                                                    -- everything else lies along
end
function FLOW(x, y)
  local j, i = math.floor(y / F.ang.d) + 1, math.floor(x / F.ang.d) + 1
  local r = F.coh.rows[j]; local c = r and r[i] or 0
  if c < 0.14 then return default_flow(x, y) end
  return F.ang.rows[j][i]
end
function FLOW2(x, y)
  local j, i = math.floor(y / F.ang2.d) + 1, math.floor(x / F.ang2.d) + 1
  local r = F.coh2.rows[j]; local c = r and r[i] or 0
  if c < 0.2 then return FLOW(x, y) end
  return F.ang2.rows[j][i]
end
function fur(m, g, G, o)
  work(m, {hand="body", tool={kind=o.kind or "filbert", width=o.w, lay=2.3}, pile=g.P[math.ceil(g.K / 2)], piles=group_piles(g, G), coverage=o.cov or 2.8, clip=(o.clip ~= false),
           angle=o.flow or FLOW, angle_jitter=o.jitter or 0.12, length=o.length, mix_jitter=0.02, fill=true})
  dry_all(o.at)
end
function polys(list) local m = poly(list[1]); for k = 2, #list do m = m + poly(list[k]) end; return m end
function box(x0, y0, x1, y1) return poly({{x0, y0}, {x1, y0}, {x1, y1}, {x0, y1}}) end
WATERM = poly(F.o_topw[1]) + poly(F.o_wallw[1]) + polys(F.o_foam)      -- whole: what stands in the water is painted over it
FALLM = polys(F.o_fall); STRAWM = polys(F.o_straw); PIPEM = polys(F.o_pipe)
RIMM = polys(F.o_rim):grow(1.2); FLANKM = polys(F.o_flank)
DUCKM = polys(F.o_duck)
WATER_AT = {{150, 400}, {480, 330}, {480, 440}, {700, 430}, {840, 330}, {300, 470}, {600, 475}}
FALL_AT = {{600, 60}, {680, 200}, {760, 60}, {640, 340}, {720, 340}}
STRAW_AT = {{312, 60}, {300, 250}, {325, 360}, {822, 670}}
RIM_AT = {{80, 470}, {300, 520}, {600, 525}, {880, 500}, {920, 400}}
IRON_AT = {{250, 590}, {500, 600}, {760, 590}, {380, 680}, {700, 685}}
DUCK_AT = {{800, 375}, {830, 400}, {790, 400}, {845, 395}}
