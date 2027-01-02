-- The face, on dry paint. Two bites for the sockets: the left one newer, its lower inner wall still pale where
-- the light gets in; the right one old, dark all through, the skin round it puckered. A small bite for the nose.
-- Then the skin itself gives way along the line where a jaw would be, splitting between "teeth", and at the
-- right-hand end, where the rot is furthest on, it has just torn: a flap hangs and the wet is running out.
flesh    = pile{{"lead white", 3}, {"yellow ochre", 0.9}, {"raw umber", 0.15}, name="flesh"}
flesh_b  = pile{{"yellow ochre", 1.6}, {"lead white", 1.4}, {"burnt sienna", 0.5}, {"raw umber", 0.4}, name="flesh_b"}
deep     = pile{{"raw umber", 2.6}, {"burnt sienna", 0.7}, {"Prussian blue", 0.35}, name="deep"}
wet      = pile{{"burnt sienna", 1.4}, {"yellow ochre", 1}, {"raw umber", 0.6}, medium=0.5, name="wet"}
glint    = pile{{"lead white", 3}, {"yellow ochre", 0.3}, name="glint"}
function dabs(b, k0, v0, a, c, n, p, press)
  for i = 1, n do
    local t, r = rnd() * 6.2832, math.sqrt(rnd())
    local x, y = at(k0 + a * r * math.cos(t), v0 + c * r * math.sin(t))
    b:reload(p, 1); b:touch(x, y, {pressure=press})
  end
end
function line(b, pts, p, press, wob)   -- pts in (k, v)
  local o = {}
  for i, q in ipairs(pts) do local x, y = at(q[1], q[2]); o[i] = {x, y, (q[3] or 1) * press} end
  b:reload(p, 1); b:gesture(o, {wobble=wob or 0.5})
end
big = brush{kind="round", width=30, lay=2.5}
mid = brush{kind="round", width=17, lay=2.5}
thin = brush{kind="round", width=7, lay=2}
fine = brush{kind="round", width=4.5, lay=2}
-- left socket (the newer bite)
LK, LV = -0.43, -0.20
dabs(big, LK, LV, 0.21, 0.21, 34, red_d, 0.85)
dabs(big, LK, LV, 0.17, 0.17, 30, deep, 0.85)
dabs(mid, LK + 0.05, LV + 0.09, 0.11, 0.07, 16, flesh_b, 0.7)
dabs(mid, LK + 0.07, LV + 0.12, 0.08, 0.04, 9, flesh, 0.6)
for i = 0, 4 do local k = LK - 0.10 + i * 0.055; line(thin, {{k, LV + 0.10}, {k + 0.004, LV + 0.19}}, deep, 0.5, 0.3) end   -- tooth marks in the pale wall
-- right socket (the old one)
RK, RV = 0.37, -0.19
dabs(big, RK, RV, 0.20, 0.22, 40, deep, 0.9)
dabs(mid, RK + 0.03, RV + 0.12, 0.10, 0.05, 8, br_m, 0.5)
for i = 0, 10 do   -- the skin puckered toward it
  local t = i / 11 * 6.2832 + 0.3
  local c, s = math.cos(t), math.sin(t)
  line(fine, {{RK + 0.21 * c, RV + 0.23 * s}, {RK + 0.30 * c, RV + 0.33 * s, 0.6}}, br_d, 0.6, 0.8)
end
-- nose
dabs(mid, -0.085, 0.215, 0.035, 0.05, 8, deep, 0.85)
dabs(mid, 0.015, 0.215, 0.035, 0.05, 8, deep, 0.85)
dabs(mid, -0.035, 0.14, 0.03, 0.05, 6, deep, 0.8)
line(fine, {{-0.14, 0.27}, {-0.10, 0.295}, {-0.05, 0.285}}, flesh_b, 0.5, 0.3)
-- the jaw line: tight on the sound side, gaping on the rotten side
function jaw(k) return 0.60 - 0.10 * k * k - 0.02 * k end
jl = {}
for i = 0, 12 do local k = -0.56 + 1.2 * i / 12; jl[#jl + 1] = {k, jaw(k), 0.45 + 0.55 * i / 12} end
line(thin, jl, deep, 0.9, 0.7)
jl2 = {}
for i = 5, 12 do local k = -0.56 + 1.2 * i / 12; jl2[#jl2 + 1] = {k, jaw(k) + 0.025, 0.4 + 0.6 * (i - 5) / 7} end
line(mid, jl2, deep, 0.75, 0.8)
for i = 0, 10 do   -- splits across it, and the tabs of skin between them catching the light
  local k = -0.46 + i * 0.105
  local g = 0.06 + 0.05 * i / 10
  line(fine, {{k, jaw(k) - g * 1.4}, {k + 0.006, jaw(k)}, {k + 0.004, jaw(k) + g}}, deep, 0.7, 0.5)
  local tooth = (i < 4) and red_l or br_l
  line(thin, {{k + 0.035, jaw(k + 0.035) - g * 1.1}, {k + 0.04, jaw(k + 0.04) - 0.022}}, tooth, 0.55, 0.3)
  line(fine, {{k + 0.06, jaw(k + 0.06) - g * 0.9}, {k + 0.062, jaw(k + 0.06) - 0.03}}, flesh_b, 0.5, 0.2)
end
-- the moment it gives up: the tear at the right end, the flap, the wet
fx, fy = at(0.66, jaw(0.66))
dabs(mid, 0.70, jaw(0.7) + 0.05, 0.07, 0.07, 14, deep, 0.9)
dabs(mid, 0.69, jaw(0.7) + 0.035, 0.045, 0.035, 7, wet, 0.7)
thin:reload(br_m, 1); thin:gesture({{fx + 6, fy - 26, 0.9}, {fx + 34, fy - 6, 0.9}, {fx + 52, fy + 30, 0.8}, {fx + 50, fy + 62, 0.5}}, {wobble=0.8})   -- the flap
fine:reload(br_l, 1); fine:gesture({{fx + 12, fy - 28, 0.6}, {fx + 40, fy - 8, 0.6}, {fx + 57, fy + 26, 0.5}}, {wobble=0.5})
bx, by = at(0.66, jaw(0.66) + 0.10)
fine:reload(wet, 1); fine:gesture({{bx, by, 0.7}, {bx - 3, by + 40, 0.6}, {bx + 2, by + 84, 0.6}, {bx, CY + RY * 1.0, 0.5}}, {wobble=0.6})   -- the run
mid:reload(wet, 1); mid:touch(bx + 1, CY + RY * 1.02, {pressure=0.5}); mid:touch(bx + 16, CY + RY * 1.03, {pressure=0.4})
fine:reload(glint, 1); fine:touch(bx - 2, by + 44, {pressure=0.5}); fine:touch(bx + 6, CY + RY * 1.018, {pressure=0.4})
fine:touch(fx + 30, fy + 24, {pressure=0.4})
-- wrinkles in the rotten skin, sagging, each with its lit lower lip
for i = 0, 7 do
  local v = -0.62 + i * 0.105 + 0.03 * rnd()
  if not (v > -0.45 and v < 0.06) then
    line(fine, {{0.22, v + 0.02, 0.4}, {0.45, v + 0.06}, {0.70, v + 0.05}, {0.9, v - 0.01, 0.4}}, br_d, 0.6, 1.4)
    line(fine, {{0.30, v + 0.055, 0.3}, {0.5, v + 0.085, 0.7}, {0.72, v + 0.075, 0.3}}, br_l, 0.45, 1.2)
  end
end
for i = 0, 3 do local v = -0.40 + i * 0.13; line(fine, {{0.64, v, 0.4}, {0.80, v + 0.03}, {0.94, v - 0.01, 0.4}}, br_d, 0.55, 1.3) end
-- the sound side: the light on taut skin, and deeper red turning under
line(mid, {{-0.60, -0.62, 0.4}, {-0.66, -0.50, 0.7}, {-0.69, -0.38, 0.3}}, glint, 0.45, 0.3)
line(thin, {{-0.57, -0.60, 0.5}, {-0.62, -0.50, 0.5}}, glint, 0.6, 0.2)
for i = 0, 5 do local k = -0.9 + i * 0.07; line(mid, {{k, 0.35, 0.4}, {k + 0.01, 0.6, 0.7}, {k + 0.03, 0.85, 0.5}}, red_d, 0.5, 0.5) end
-- the pit and the stalk
px, py = at(0, -0.93)
big:reload(deep, 1); big:touch(px - 14, py + 6, {pressure=0.7}); big:touch(px + 14, py + 6, {pressure=0.7}); big:touch(px, py + 2, {pressure=0.6})
thin:reload(deep, 1); thin:gesture({{px - 2, py + 8, 0.9}, {px + 6, py - 26, 0.9}, {px + 22, py - 58, 0.8}, {px + 30, py - 70, 0.6}}, {wobble=0.4})
fine:reload(br_l, 1); fine:gesture({{px - 5, py - 4, 0.5}, {px + 3, py - 30, 0.5}, {px + 17, py - 58, 0.4}}, {wobble=0.2})
