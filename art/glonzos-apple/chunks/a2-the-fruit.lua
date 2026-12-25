-- The apple as longitudes: strokes that run from the stalk pit round the form to the base, each in four or five
-- lengths so the colour can change on the way. Wet into wet, so neighbours melt. No mask.
CX, CY, RY = W * 0.47, H * 0.50, H * 0.30
function RX(v) local n = 1 - 0.20 * math.max(v, 0) ^ 1.5; return W * 0.305 * n end   -- shoulders wide, base narrower, as a skull is
seed = 4711; function rnd() seed = (seed * 16807) % 2147483647; return seed / 2147483647 end
red_l = pile{{"vermilion", 2}, {"lead white", 0.9}, {"yellow ochre", 0.7}, name="red_l"}
red_m = pile{{"vermilion", 2.2}, {"burnt sienna", 0.8}, name="red_m"}
red_d = pile{{"vermilion", 1}, {"burnt sienna", 1.5}, {"raw umber", 1}, {"Prussian blue", 0.15}, name="red_d"}
green = pile{{"yellow ochre", 2}, {"lead white", 1.1}, {"viridian", 0.35}, name="green"}
dull  = pile{{"vermilion", 0.8}, {"burnt sienna", 1.4}, {"yellow ochre", 1}, {"raw umber", 0.5}, name="dull"}
br_l  = pile{{"yellow ochre", 2}, {"burnt sienna", 1}, {"lead white", 0.8}, {"raw umber", 0.5}, name="br_l"}
br_m  = pile{{"burnt sienna", 1.5}, {"raw umber", 1.5}, {"yellow ochre", 0.6}, name="br_m"}
br_d  = pile{{"raw umber", 2.5}, {"burnt sienna", 0.5}, {"Prussian blue", 0.4}, name="br_d"}
rot   = pile{{"raw umber", 2}, {"Prussian blue", 0.8}, {"viridian", 0.3}, name="rot"}
function decay(k, v) return clamp((k + 0.12) / 0.85 + 0.22 * v, 0, 1) end
function light(k, v) return clamp(0.56 - 0.50 * k - 0.36 * v, 0, 1) end
function choose(k, v)
  local d, L = decay(k, v) + (rnd() - 0.5) * 0.22, light(k, v) + (rnd() - 0.5) * 0.14
  if d < 0.34 then
    if v < -0.55 and rnd() < 0.55 then return green end
    if L > 0.66 then return red_l elseif L > 0.36 then return red_m else return red_d end
  elseif d < 0.56 then
    if L > 0.55 then return (rnd() < 0.5) and dull or br_l elseif L > 0.3 then return dull else return red_d end
  else
    if d > 0.9 and v > 0.25 then return rot end
    if L > 0.42 then return br_l elseif L > 0.2 then return br_m else return br_d end
  end
end
function at(k, v)   -- a point on the apple's face; the rotten side has slumped a little
  local s = math.sqrt(math.max(1 - v * v, 0))
  local slump = 0.035 * H * clamp(decay(k, v) - 0.5, 0, 0.5) * 2 * clamp(v + 0.3, 0, 1)
  return CX + k * RX(v) * s, CY + v * RY + slump
end
-- its shadow where it meets the table, before the fruit
sh = brush{kind="filbert", width=30, lay=2}
sh:reload(br_d, 1); sh:gesture({{CX - W * 0.20, CY + RY * 0.985, 0.5}, {CX, CY + RY * 1.02, 0.8}, {CX + W * 0.2, CY + RY * 1.03, 0.9}, {CX + W * 0.33, CY + RY * 1.02, 0.6}}, {wobble=0.5})
fb = brush{kind="filbert", width=25, lay=2.5}
N = 31
order = {}
for i = 0, N - 1 do order[#order + 1] = i end
for _, i in ipairs(order) do
  local k = -0.985 + 1.97 * i / (N - 1)
  local cuts = {-0.93, -0.55, -0.15, 0.25, 0.62, 0.95}
  for j = 1, #cuts - 1 do
    local v0, v1 = cuts[j], cuts[j + 1]
    local vm = (v0 + v1) / 2
    local p = choose(k, vm)
    local wob = 0.4 + 2.2 * clamp(decay(k, vm) - 0.45, 0, 0.55)
    local x0, y0 = at(k, v0 - 0.03); local xm, ym = at(k, vm); local x1, y1 = at(k, v1 + 0.03)
    fb:reload(p, 1)
    fb:gesture({{x0, y0, 0.85}, {xm, ym, 0.9}, {x1, y1, 0.85}}, {wobble=wob})
  end
end
-- the pit the stalk sits in
pb = brush{kind="round", width=22, lay=2.5}
sx, sy = at(-0.02, -0.86)
pb:reload(red_d, 1); pb:touch(sx, sy, {pressure=0.8}); pb:reload(br_d, 0.8); pb:touch(sx + 4, sy + 3, {pressure=0.6})
