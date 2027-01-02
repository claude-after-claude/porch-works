-- The apple as longitudes. First try: each longitude cut at the same five heights, which made a beach ball in
-- bands. Now: one whole stroke per longitude in the colour its place asks for, then some hundreds of shorter
-- strokes begun at random heights along the same lines, wet into wet. No mask.
CX, CY, RY = W * 0.47, H * 0.50, H * 0.30
function RX(v) local n = 1 - 0.26 * math.max(v, 0) ^ 1.4; return W * 0.31 * n end   -- shoulders wide, base narrower, as a skull is
seed = 4711; function rnd() seed = (seed * 16807) % 2147483647; return seed / 2147483647 end
red_l = pile{{"vermilion", 2.4}, {"yellow ochre", 0.7}, {"lead white", 0.3}, name="red_l"}
red_m = pile{{"vermilion", 2.2}, {"burnt sienna", 0.8}, name="red_m"}
red_d = pile{{"vermilion", 1}, {"burnt sienna", 1.5}, {"raw umber", 1}, {"Prussian blue", 0.15}, name="red_d"}
green = pile{{"yellow ochre", 2}, {"lead white", 1.1}, {"viridian", 0.35}, name="green"}
dull  = pile{{"vermilion", 0.8}, {"burnt sienna", 1.4}, {"yellow ochre", 1}, {"raw umber", 0.5}, name="dull"}
br_l  = pile{{"yellow ochre", 2}, {"burnt sienna", 1}, {"lead white", 0.8}, {"raw umber", 0.5}, name="br_l"}
br_m  = pile{{"burnt sienna", 1.5}, {"raw umber", 1.5}, {"yellow ochre", 0.6}, name="br_m"}
br_d  = pile{{"raw umber", 2.5}, {"burnt sienna", 0.5}, {"Prussian blue", 0.4}, name="br_d"}
rot   = pile{{"raw umber", 2.6}, {"burnt sienna", 0.5}, {"Prussian blue", 0.3}, name="rot"}
function decay(k, v) return clamp((k + 0.10) / 0.85 + 0.22 * v, 0, 1) end
function light(k, v) return clamp(0.60 - 0.52 * k - 0.40 * v, 0, 1) end
function choose(k, v, jd)
  local d, L = decay(k, v) + (rnd() - 0.5) * jd, light(k, v) + (rnd() - 0.5) * 0.2
  if d < 0.36 then
    if v < -0.5 and rnd() < 0.4 then return green end
    if L > 0.62 then return red_l elseif L > 0.34 then return red_m else return red_d end
  elseif d < 0.58 then
    if L > 0.55 then return (rnd() < 0.5) and dull or br_l elseif L > 0.3 then return dull else return red_d end
  else
    if d > 0.92 and v > 0.3 then return rot end
    if L > 0.40 then return br_l elseif L > 0.18 then return br_m else return br_d end
  end
end
function at(k, v)   -- a point on the apple's face: full shoulders, a flattish base, and the rotten side slumped a little
  local s = math.max(1 - math.abs(v) ^ 2.5, 0) ^ (1 / 2.5)
  local slump = 0.03 * H * clamp(decay(k, v) - 0.5, 0, 0.5) * 2 * clamp(v + 0.3, 0, 1)
  return CX + k * RX(v) * s, math.min(CY + v * RY + slump, CY + RY * 1.0)
end
function stroke(b, k, v0, v1, p, press, wob)
  local pts, n = {}, 6
  for i = 0, n do local v = v0 + (v1 - v0) * i / n; local x, y = at(k, v); pts[#pts + 1] = {x, y, press} end
  b:reload(p, 1); b:gesture(pts, {wobble=wob})
end
-- where it meets the table
sh = brush{kind="filbert", width=22, lay=2}
sh:reload(br_d, 1); sh:gesture({{CX - W * 0.10, CY + RY * 1.0, 0.4}, {CX + W * 0.05, CY + RY * 1.012, 0.8}, {CX + W * 0.2, CY + RY * 1.012, 0.7}}, {wobble=0.4})
fb = brush{kind="filbert", width=26, lay=2.5}
N = 33
for i = 0, N - 1 do
  local k = -0.985 + 1.97 * i / (N - 1)
  stroke(fb, k, -0.97, 0.0, choose(k, -0.45, 0.1), 0.9, 0.4)
  stroke(fb, k, -0.05, 0.97, choose(k, 0.45, 0.1), 0.9, 0.4 + 1.5 * clamp(decay(k, 0.45) - 0.45, 0, 0.55))
end
sb = brush{kind="filbert", width=21, lay=2.5}
for n = 1, 300 do
  local k = -0.97 + 1.94 * rnd()
  local v0 = -0.95 + 1.6 * rnd()
  local v1 = math.min(v0 + 0.18 + 0.3 * rnd(), 0.97)
  local vm = (v0 + v1) / 2
  stroke(sb, k, v0, v1, choose(k, vm, 0.34), 0.55 + 0.3 * rnd(), 0.5 + 2.4 * clamp(decay(k, vm) - 0.45, 0, 0.55))
end
