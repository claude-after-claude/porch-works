-- the shadows' second coat, and the joints between the boards: each in its own fence's tone, a step down (a dark
-- line over lit wood is ink)
JOINT_N = pile{{"lead white", 1.5}, {"raw umber", 1.5}, {"yellow ochre", 0.8}, {"burnt sienna", 0.5}, name="a joint in the north fence"}
JOINT_W = pile{{"lead white", 4}, {"yellow ochre", 1.5}, {"raw umber", 0.7}, {"burnt sienna", 0.5}, name="a joint in the west fence"}
dry_all({GAT["yd/fence-n"], GAT["yd/fence-w"], GAT["yd/plant3-on-n0"]})
on_fences()
local jn, jw = nil, nil
for _, b in ipairs(BOARDS_N) do
  local m = ribbon({{b[1], b[2]}, {b[1], b[5]}}, 1.3)
  jn = jn and (jn + m) or m
end
for _, b in ipairs(BOARDS_W) do
  local m = ribbon({{b[1], b[2]}, {b[1], b[2] - b[5]}}, 1.3)
  jw = jw and (jw + m) or m
end
dry_all({GAT["yd/fence-n"], GAT["yd/fence-w"], GAT["yd/plant3-on-n0"]})
lay(jn * (fnm - (onn or fnm * 0)), JOINT_N, {w=2, angle=UP, jitter=0.02, length={20, 60}})
lay(jw * (fwm - (onw or fwm * 0)), JOINT_W, {w=2, angle=UP, jitter=0.02, length={20, 60}})
fnm, fwm, onn, onw, farm = nil, nil, nil, nil, nil
