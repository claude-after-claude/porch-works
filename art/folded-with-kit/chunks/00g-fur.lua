-- which mix, and which way the fur runs, at a place (fields from build.py)
function idx_at(G, x, y)
  local row = G.rows[math.floor(y / G.d) + 1]; if not row then return -1 end
  local b = row:byte(math.floor(x / G.d) + 1); if not b then return -1 end
  return b - 97
end
EAR3_AXIS = math.atan(429, -162)        -- the hanging ear, base to tip
EAR_AXIS = math.atan(530, 220)          -- the standing ears
function default_flow(x, y)
  if x < 440 and y > 335 then return EAR3_AXIS end
  if y < 300 then return EAR_AXIS end
  if y > 575 and x < 640 then return 1.45 end                 -- down the neck
  return math.atan(180, 306)                                   -- from the nose back to the nape
end
function FLOW(x, y)
  local j, i = math.floor(y / F.ang.d) + 1, math.floor(x / F.ang.d) + 1
  local r = F.coh.rows[j]; local c = r and r[i] or 0
  if c < 0.14 then return default_flow(x, y) end
  return F.ang.rows[j][i]
end
HEADM = poly(F.head[1])
EAR3 = poly(F.ear[1])
EAR3_ONLY = EAR3 * (-(HEADM:shrink(3)))
-- is a point inside the head's outline? (even-odd, on the polygon itself)
function HEAD_IN(x, y)
  local p = F.head[1]; local n = #p; local inside = false; local j = n
  for i = 1, n do
    local xi, yi, xj, yj = p[i][1], p[i][2], p[j][1], p[j][2]
    if ((yi > y) ~= (yj > y)) and (x < (xj - xi) * (y - yi) / (yj - yi) + xi) then inside = not inside end
    j = i
  end
  return inside
end
FUR_AT = {{560, 300}, {620, 470}, {500, 620}, {420, 120}, {330, 560}, {300, 640}, {700, 520}, {470, 200}}
function fur_piles(G)
  local t = {}
  for k = 0, 13 do t[#t + 1] = {FP[k + 1], function(x, y) return (idx_at(G, x, y) == k) and 1 or 0.003 end} end
  return t
end
function fur(m, G, o)
  if BOX then m = m * BOX end
  work(m, {hand="body", tool={kind=o.kind or "filbert", width=o.w, lay=2.3}, pile=FP[7], piles=fur_piles(G), coverage=o.cov or 2.8, clip=(o.clip ~= false),
           angle=FLOW, angle_jitter=o.jitter or 0.16, length=o.length, mix_jitter=0.02, fill=true})
  dry_all(FUR_AT)
end
function fur_mixes() FP = {}; for k = 0, 13 do FP[k + 1] = mix(string.format("f%02d", k)) end end
