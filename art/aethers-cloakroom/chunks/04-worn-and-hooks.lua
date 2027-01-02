-- "The walls are dark green, worn shiny where shoulders have brushed them." "Nine brass hooks. Eight are empty."
-- Under each hook its own polished place, where one coat after another has hung and been taken down: a soft lighter
-- tone inside the wall's tone, most where I see the wall at a graze. Then the hooks, which in this light are dark
-- shapes that each hold one small light from the window. Eight lights in a row is how the empty ones are kept.
local days = 0
while (drying(800, 500) ~= "dry" or drying(620, 520) ~= "dry" or drying(300, 600) ~= "dry") and days < 400 do wait(2 * 24 * 60); days = days + 2 end
palette{scrape={F1, F2, F3, F4, SKY, SKY_G, AIR, REVEAL, CURTAIN_D, GROUT}}
-- (Glazed on, the patches came out as a row of pale tongues, ghosts of coats, which is the one thing aether asked not
-- to have. So: body paint one step above whatever the wall is at that place, laid loosely, and blended out into it.)
WORN_N = pile{{"bone black", 1.9}, {"viridian", 1.1}, {"raw umber", 0.9}, {"lead white", 0.9}, {"yellow ochre", 0.15}}    -- about 48,57,53: over the darkest wall
WORN_F = pile{{"bone black", 0.9}, {"viridian", 0.9}, {"raw umber", 0.6}, {"lead white", 2.9}, {"yellow ochre", 0.3}, {"cobalt blue", 0.04}}   -- about 92,103,99: by the far corner
local rn = noise{seed=9, period=2, octaves=1}
for i = 0, 8 do
  local z = 1.0 + 0.2 * i
  local j = rn:at01(i * 5.3, 1.7)                                  -- no two patches the same height or width
  local a, b = P3(XR, 1.42 - 0.03 * j, z - 0.06 - 0.02 * j), P3(XR, 1.42, z + 0.06)
  local c, d = P3(XR, 1.16 + 0.08 * j, z + 0.045), P3(XR, 1.12 + 0.1 * j, z - 0.05)
  local m = poly({a, b, c, d}, true)
  local t = i / 8
  work(m:shrink(2), {hand="body", tool={kind="filbert", width=math.max(6, 0.04 * SC(XR, z))}, pile=WORN_N, piles={{WORN_N, 1 - t}, {WORN_F, t}},
                     coverage=1.3 + 0.9 * t, angle=math.pi / 2, angle_jitter=0.3, length={20, 60}, mix_jitter=0.05, seed=20 + i})
  blend(m:grow(10 + 30 / (z * z)), {angle=math.pi / 2})
end
-- the left wall's band, a sliver of it
local lm = poly({P3(XL, 1.44, 2.0), P3(XL, 1.44, ZF), P3(XL, 1.14, ZF), P3(XL, 1.14, 2.0)})
work(lm:shrink(2), {hand="body", tool={kind="filbert", width=7}, pile=WORN_N, piles={{WORN_N, 0.5}, {WORN_F, 0.5}}, coverage=1.6, angle=math.pi / 2, length={15, 40}, seed=13})
blend(lm:grow(8), {angle=math.pi / 2})

-- the rail: a shade under the wall's own tone, so it is lost toward me where the wall is as dark as it is
RAIL = pile{{"bone black", 2.4}, {"viridian", 0.9}, {"raw umber", 1.2}, {"lead white", 0.5}}
local zs = {}
for z = 0.75, 2.8, 0.15 do zs[#zs + 1] = z end
for i = 1, #zs - 1 do
  local rb = brush{kind="flat", width=math.max(3, 0.045 * SC(XR, zs[i]))}
  rb:reload(RAIL, 0.9); rb:stroke({P3(XR, 1.49, zs[i] - 0.01), P3(XR, 1.49, zs[i + 1] + 0.01)}, {pressure=0.7, ramps={0.01, 0.01}})
end
-- the hooks
BRASS_D = pile{{"raw umber", 2.0}, {"yellow ochre", 0.5}, {"bone black", 2.6}}                   -- a dark warm shape
BRASS_M = pile{{"yellow ochre", 1.5}, {"raw umber", 2.0}, {"bone black", 1.0}}   -- its turned side
GLINT   = pile{{"Naples yellow", 2.5}, {"lead white", 3}, {"yellow ochre", 0.6}}                 -- 243,197,96
HOOKS = {}
for i = 0, 8 do
  local z = 1.0 + 0.2 * i
  local s = SC(XR, z)
  local w = math.max(3, 0.013 * s)
  local j = rn:at01(i * 2.9, 7.7) - 0.5                              -- each hook a little its own: reach and upturn
  local a, b = P3(XR - 0.004, 1.5, z), P3(XR - 0.05, 1.462 - 0.006 * j, z)
  local c, d = P3(XR - 0.088 - 0.006 * j, 1.478, z), P3(XR - 0.097 - 0.008 * j, 1.545 + 0.008 * j, z)
  local pl = brush{kind="round", width=w * 1.5}
  pl:reload(BRASS_D, 0.9); pl:touch(a[1], a[2], {pressure=0.8, drag={0, w * 0.5}})
  local arm = brush{kind="round", width=w, point=0.15, lay=1.6}
  arm:reload(BRASS_D, 0.95)
  arm:gesture({{a[1], a[2], 0.85}, {b[1], b[2], 0.7}, {c[1], c[2], 0.65}, {d[1], d[2], 0.8}})
  -- the side that turns to the window: a duller brass along the upright
  local ln = brush{kind="rigger", width=math.max(1.3, w * 0.35), point=0.8}
  ln:reload(BRASS_M, 0.8); ln:gesture({{c[1] - w * 0.25, c[2] - 1, 0.3}, {d[1] - w * 0.25, d[2], 0.5}})
  -- the knob, and the one light on it, flicked on
  local kn = brush{kind="round", width=w * 1.25, lay=2}
  kn:reload(BRASS_D, 0.95); kn:touch(d[1], d[2] - w * 0.3, {pressure=0.8})
  local gl = brush{kind="round", width=math.max(2.4, w * 0.75), lay=3}
  gl:reload(GLINT, 1); gl:touch(d[1] - w * 0.3, d[2] - w * 0.5, {pressure=0.8})
  ln:reload(GLINT, 0.9); ln:gesture({{c[1] - w * 0.35, c[2] - w * 0.6, 0.15}, {d[1] - w * 0.4, d[2] + w * 0.6, 0.4}})
  HOOKS[i + 1] = {z=z, s=s, w=w, knob={d[1], d[2] - w * 0.3}}
end
print(string.format("hooks at x = %s", table.concat((function() local t = {} for i = 1, 9 do t[i] = string.format("%.0f", HOOKS[i].knob[1]) end return t end)(), ", ")))
