-- "Nine brass hooks. Eight are empty." In this light a hook is a dark warm shape that holds one small light from
-- the window. Eight lights in a row is how the empty ones are kept: the brass is bright where hands still go.
BRASS_D = pile{{"raw umber", 2.0}, {"yellow ochre", 0.5}, {"bone black", 2.6}}                   -- a dark warm shape
BRASS_M = pile{{"yellow ochre", 1.5}, {"raw umber", 2.0}, {"bone black", 1.0}}                   -- its turned side
GLINT   = pile{{"Naples yellow", 2.5}, {"lead white", 3}, {"yellow ochre", 0.6}}                 -- 243,197,96
CAST = pile{{"bone black", 2.5}, {"viridian", 0.8}, {"raw umber", 1}, medium=0.5}
local rn = noise{seed=9, period=2, octaves=1}
KNOBS = {}
for i = 1, 9 do
  local z = HOOK_Z[i]
  local s = SC(XR, z)
  local w = math.max(3.2, 0.014 * s)
  local j = rn:at01(i * 2.9, 7.7) - 0.5                              -- each hook a little its own: reach and upturn
  local a, b = P3(XR - 0.004, 1.5, z), P3(XR - 0.05, 1.458 - 0.006 * j, z)
  local c, d = P3(XR - 0.09 - 0.006 * j, 1.474, z), P3(XR - 0.10 - 0.008 * j, 1.545 + 0.008 * j, z)
  -- the back plate: an upright oval of brass on the rail
  local pl = brush{kind="round", width=w * 1.5}
  pl:reload(BRASS_D, 0.9); pl:touch(a[1], a[2] - w * 0.5, {pressure=0.8, drag={0, w * 1.3}})
  local arm = brush{kind="round", width=w, point=0.15, lay=1.6}
  arm:reload(BRASS_D, 0.95)
  arm:gesture({{a[1], a[2], 0.9}, {b[1], b[2], 0.72}, {c[1], c[2], 0.65}, {d[1], d[2], 0.8}})
  -- the side that turns to the window: a duller brass along the upright
  local ln = brush{kind="rigger", width=math.max(1.3, w * 0.35), point=0.8}
  ln:reload(BRASS_M, 0.8); ln:gesture({{c[1] - w * 0.25, c[2] - 1, 0.3}, {d[1] - w * 0.25, d[2], 0.5}})
  ln:reload(BRASS_M, 0.7); ln:gesture({{a[1] - w * 0.4, a[2] - w * 0.9, 0.3}, {a[1] - w * 0.4, a[2] + w * 0.5, 0.3}})
  -- the knob, and the one light on it, flicked on
  local kn = brush{kind="round", width=w * 1.3, lay=2}
  kn:reload(BRASS_D, 0.95); kn:touch(d[1], d[2] - w * 0.3, {pressure=0.8})
  local gl = brush{kind="round", width=math.max(2.4, w * 0.7), lay=3}
  gl:reload(GLINT, 1); gl:touch(d[1] - w * 0.3, d[2] - w * 0.5, {pressure=0.8})
  KNOBS[i] = {z=z, s=s, w=w, at={d[1], d[2] - w * 0.3}}
end
print(string.format("hooks at x = %s", table.concat((function() local t = {} for i = 1, 9 do t[i] = string.format("%.0f", KNOBS[i].at[1]) end return t end)(), ", ")))
