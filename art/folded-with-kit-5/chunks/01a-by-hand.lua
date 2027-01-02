-- Every load of the brush, in the order draw.py wrote them. A stroke's widest point picks the brush; its pressure
-- follows the width I gave at each point.
local brs = {}
local function B(kind, w)
  local key = math.max(1.2, math.floor(w * 2 + 0.5) / 2)
  local id = kind .. key
  if not brs[id] then brs[id] = brush{kind=kind, width=key} end
  return brs[id], key
end
for _, s in ipairs(HAND) do
  if s.dry then dry_all(GRID); clear()      -- a fresh palette for what comes next: no pile is scraped while its coat is wet
  else
    local wmax = 0; for _, q in ipairs(s.pts) do if q[3] > wmax then wmax = q[3] end end
    local br, key = B(s.kind or "filbert", wmax)
    local g = {}
    for i, q in ipairs(s.pts) do g[i] = {q[1], q[2], br:pressure_for(math.max(1.0, math.min(q[3], key)))} end
    br:reload(mix(s.k), s.load or 0.9); br:gesture(g, {wobble=s.wobble or 0.05})
  end
end
dry_all(GRID)
