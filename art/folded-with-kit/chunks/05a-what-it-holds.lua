-- WHAT IT HOLDS IN ITS MOUTH: a red cord, hanging straight down past the fold.
clear(); dry_all(FUR_AT)
local cd, c, cl, rimp = mix("cordd"), mix("cord"), mix("cordl"), mix("rim")
local path = {{727, 549}, {730, 572}, {735, 610}, {742, 655}, {749, 712}}
for k = 1, #path - 1 do stroke(path[k], path[k + 1], cd, 6.2, {kind="round", piece=40}) end
dry_all({{735, 610}, {742, 655}})
for k = 1, #path - 1 do stroke(path[k], path[k + 1], c, 4.6, {kind="round", piece=40}) end
dry_all({{735, 610}, {742, 655}})
-- the twist of it: short light turns, one every seven units
for k = 1, #path - 1 do
  local a, b = path[k], path[k + 1]; local dx, dy = b[1] - a[1], b[2] - a[2]; local L = math.sqrt(dx * dx + dy * dy)
  local n = math.floor(L / 7)
  for i = 0, n - 1 do local t = (i + 0.5) / n; local x, y = a[1] + dx * t, a[2] + dy * t
    line({{x - 2.1, y - 1.6}, {x + 0.2, y + 1.4}}, cl, 1.3, {load=0.6, ends=0.7, wobble=0.05}) end
end
-- where it goes in between the lips
dab(726.5, 548.5, rimp, 3.2)
