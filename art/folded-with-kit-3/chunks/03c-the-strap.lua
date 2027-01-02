-- WRONG ON PURPOSE: the helmet has a chin strap. Nobody has settled what a cassowary's helmet is for; this one is
-- worn. Tan leather from under the helmet's back edge, down behind the eye and under the jaw, with a brass buckle.
-- It goes on before the helmet, which then covers its upper end; under the jaw it stops where the bird stops.
clear(); dry_all(ZAT.skin)
local sd, st, sl, bd, bb = mix("strapd"), mix("strap"), mix("strapl"), mix("brassd"), mix("brass")
local path = {{553, 256}, {546, 280}, {541, 304}, {546, 345}, {565, 380}, {592, 402}}      -- inside the head all the way: the first two tries ran along its back edge, half on the paper
local pts = {}; local gone = false
for k = 1, #path - 1 do
  local a, b = path[k], path[k + 1]
  for s = (k == 1) and 0 or 1, 8 do
    local u = s / 8; local x, y = a[1] + (b[1] - a[1]) * u, a[2] + (b[2] - a[2]) * u
    if k >= 4 and not on_bird(x + 2.5, y + 2.0) then gone = true end           -- under the jaw it goes out of sight
    if not gone then pts[#pts + 1] = {x, y} end
  end
end
local function band(p, w)
  for k = 1, #pts - 1, 3 do
    local e = math.min(k + 3, #pts)
    stroke(pts[k], pts[e], p, w, {kind="round", piece=30, e0=1.0, e1=(e == #pts) and 0.45 or 1.0})
  end
end
band(sd, 8.2)
dry_all({{541, 304}, {546, 345}, {565, 380}})
band(st, 5.8)
dry_all({{541, 304}, {546, 345}, {565, 380}})
-- the light along its upper edge
for k = 1, #path - 1 do
  local a, b = path[k], path[k + 1]; local dx, dy = b[1] - a[1], b[2] - a[2]; local L = math.sqrt(dx * dx + dy * dy)
  local nx, ny = dy / L, -dx / L
  if b[2] < 385 then line({{a[1] + nx * 1.6, a[2] + ny * 1.6}, {b[1] + nx * 1.6, b[2] + ny * 1.6}}, sl, 1.2, {load=0.6, ends=0.7, wobble=0.05}) end
end
dry_all({{537, 300}})
-- the buckle: a brass frame across the strap, its tongue, and two spare holes below it
local bx, by = 542.5, 322
local fr = {{bx - 6.5, by - 4.5}, {bx + 6.5, by - 3.5}, {bx + 6.0, by + 4.5}, {bx - 6.8, by + 3.5}}
for k = 1, 4 do local a, b = fr[k], fr[k % 4 + 1]; line({a, b}, bd, 2.6, {load=0.8, ends=1.0, wobble=0.03}) end
dry_all({{bx, by}})
for k = 1, 4 do local a, b = fr[k], fr[k % 4 + 1]; line({a, b}, bb, 1.5, {load=0.7, ends=1.0, wobble=0.03}) end
line({{bx - 6.0, by - 0.4}, {bx + 2.5, by + 0.3}}, bb, 1.4, {load=0.7, ends=0.9, wobble=0.03})
dab(544.6, 337, sd, 1.5); dab(548.0, 350, sd, 1.5)
