-- THE CAT (the porch's own: "it sits / and that is enough"): a dark shape, the night on its top planes, the lamp
-- along its upper edge. Its outline was traced from a photograph of a cat on a wall; the light on it is this lamp's.
clear(); group_mixes(F.cat)
pass(CATO, F.cat, F.cat.mass, {w=6, length={14, 50}, at=F.at.cat})
pass(CATO, F.cat, F.cat.fine, {w=3, length={8, 30}, at=F.at.cat})
-- its tail, lying along the joist toward us, blunt at the end: laid in the cat's darks along its length, then short
-- hairs standing off both its sides, because a tail is fur and the first one was a hose
local tp, tw = {}, {}
for i, q in ipairs(F.tail) do tp[i] = {q[1], q[2]}; tw[i] = q[3] end
TAILM = ribbon(tp, tw) + ellipse(tp[#tp][1], tp[#tp][2], tw[#tw] * 0.5, tw[#tw] * 0.5)
local function along(x, y) local a, b = tp[1], tp[#tp]; return math.atan(b[2] - a[2], b[1] - a[1]) end
lay(TAILM, F.cat.P[2], {w=3.2, passes=2, length={8, 22}, angle=along, cov=3.0, at=F.at.cat})
do
  local rnd = noise{seed=47, octaves=1, period=3}
  local br = brush{kind="round", width=1.2}; local pr = br:pressure_for(1.2)
  for i = 2, #tp do
    local a, b = tp[i - 1], tp[i]
    local dx, dy = b[1] - a[1], b[2] - a[2]; local L = math.sqrt(dx * dx + dy * dy); local tx, ty = dx / L, dy / L
    for s = 0, math.floor(L / 1.6) do
      local t = s * 1.6 / L; local x, y = a[1] + dx * t, a[2] + dy * t; local hw = (tw[i - 1] + (tw[i] - tw[i - 1]) * t) * 0.5
      for _, side in ipairs({1, -1}) do
        if inbox(x, y) and rnd:at01(x * 3.3 + side * 9, y * 3.3) < 0.55 then
          local nx, ny = -ty * side, tx * side
          local len = 1.6 + 3.0 * rnd:at01(x * 1.7 + 40, y * 1.7 + side * 5) ^ 1.5
          br:reload(F.cat.P[(s % 3 == 0) and 4 or 2], 0.5)
          br:gesture({{x + nx * (hw - 1.5), y + ny * (hw - 1.5), pr * 0.8}, {x + nx * (hw + len * 0.5) + tx * len * 0.3, y + ny * (hw + len * 0.5) + ty * len * 0.3, pr * 0.5}, {x + nx * (hw + len) + tx * len * 0.6, y + ny * (hw + len) + ty * len * 0.6, pr * 0.12}}, {wobble=0.1})
        end
      end
    end
  end
end
dry_all(F.at.cat)
