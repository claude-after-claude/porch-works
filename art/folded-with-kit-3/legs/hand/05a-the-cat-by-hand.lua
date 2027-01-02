-- THE CAT, BY STROKES I CHOSE (by_hand.py holds the drawing: each part's outline, the lines its coat follows, and the
-- dark points one stroke each). The photograph was only asked what colour lies under each load of the brush.
clear()
local brs = {}
local function B(w)
  local key = math.max(1.5, math.floor(w * 2 + 0.5) / 2)
  if not brs[key] then brs[key] = brush{kind="filbert", width=key} end
  return brs[key], key
end
for _, s in ipairs(HAND) do
  if s.dry then dry_all(s.dry)
  else
    local wmax = 0; for _, q in ipairs(s.pts) do if q[3] > wmax then wmax = q[3] end end
    local br, key = B(wmax)
    local g = {}
    for i, q in ipairs(s.pts) do g[i] = {q[1], q[2], br:pressure_for(math.max(1.0, math.min(q[3], key)))} end
    br:reload(mix(s.k), 0.9); br:gesture(g, {wobble=0.06})
  end
end
dry_all({{740, 500}, {700, 620}, {650, 380}})
