-- glonzo on the first build: "the bites are too round. obviously. because the apple is a liar."
-- A bite is not a hole. It is two or three arcs of teeth overlapping, with a scalloped edge, a flat floor scored
-- by the teeth, and a wall that catches light on the side away from the lamp. And an apple that has been eaten
-- has lost some of its outline: a bite out of the left cheek, through to the wall behind.
-- The nose is where a bite reached the core: two pips.
flesh    = pile{{"lead white", 3}, {"yellow ochre", 0.9}, {"raw umber", 0.15}, name="flesh"}
flesh_b  = pile{{"yellow ochre", 1.6}, {"lead white", 1.4}, {"burnt sienna", 0.5}, {"raw umber", 0.4}, name="flesh_b"}
flesh_o  = pile{{"yellow ochre", 1.4}, {"burnt sienna", 1.1}, {"raw umber", 0.9}, {"lead white", 0.5}, name="flesh_o"}
deep     = pile{{"raw umber", 2.6}, {"burnt sienna", 0.7}, {"Prussian blue", 0.35}, name="deep"}
wet      = pile{{"burnt sienna", 1.4}, {"yellow ochre", 1}, {"raw umber", 0.6}, medium=0.5, name="wet"}
glint    = pile{{"lead white", 3}, {"yellow ochre", 0.3}, name="glint"}
so = brush{kind="filbert", width=17, lay=2.5}
tt = brush{kind="filbert", width=11, lay=2.5}
tm = brush{kind="round", width=6, lay=2}
function lobe(k0, v0, a, c, p, tilt)   -- one arc of teeth: rows of loaded strokes, tilted
  local rows = math.floor(c * 2 / 0.03)
  for r = 0, rows do
    local t = -1 + 2 * r / rows
    local half = a * math.sqrt(math.max(1 - t * t, 0.03))
    local v = v0 + c * t
    local x0, y0 = at(k0 - half, v - tilt * half); local x1, y1 = at(k0, v); local x2, y2 = at(k0 + half, v + tilt * half)
    local xe = at(-1, v) + 3   -- never outside the fruit: dark laid on the wall shows as a blob, and patching it shows as a patch
    x0 = math.max(x0, xe); x1 = math.max(x1, xe + 4); x2 = math.max(x2, xe + 8)
    so:reload(p, 1); so:gesture({{x0, y0, 0.9}, {x1, y1, 0.95}, {x2, y2, 0.9}}, {wobble=0.5})
  end
end
function scallops(k0, v0, a, c, n, t0, t1, p, out)   -- tooth marks along part of a rim: short arcs bulging outward
  for i = 0, n - 1 do
    local t = t0 + (t1 - t0) * (i + 0.5) / n
    local dt = (t1 - t0) / n * 0.5
    local pts = {}
    for j = -1, 1 do
      local tj = t + j * dt * 0.8
      local r = 1 + ((j == 0) and out or 0)
      local x, y = at(k0 + a * r * math.cos(tj), v0 + c * r * math.sin(tj)); pts[#pts + 1] = {x, y, 0.85}
    end
    tt:reload(p, 1); tt:gesture(pts, {wobble=0.2})
  end
end
function grooves(k0, v0, a, c, n, p)   -- the floor of a bite, scored downward by the teeth
  for i = 0, n - 1 do
    local k = k0 - a * 0.8 + 1.6 * a * (i + 0.5) / n
    local h = c * math.sqrt(math.max(1 - ((k - k0) / a) ^ 2, 0.05)) * 0.8
    local x0, y0 = at(k, v0 - h * 0.5); local x1, y1 = at(k + 0.006, v0 + h)
    tm:reload(p, 1); tm:gesture({{x0, y0, 0.5}, {x1, y1, 0.65}}, {wobble=0.3})
  end
end
-- the cheek: bitten right through the outline, the wall showing; its cut face toward us, pale and browning
lobe(-1.02, 0.34, 0.20, 0.17, bg_dark, 0); lobe(-0.98, 0.50, 0.16, 0.12, bg_dark, 0)
for i = 0, 8 do
  local t = -1.25 + 2.3 * i / 8
  local x0, y0 = at(-1.02 + 0.20 * math.cos(t), 0.34 + 0.17 * math.sin(t)); local x1, y1 = at(-1.02 + 0.285 * math.cos(t), 0.34 + 0.245 * math.sin(t))
  if x0 > CX - RX(0.34) * 1.02 then tt:reload((i > 4) and flesh or flesh_b, 1); tt:gesture({{x0, y0, 0.8}, {x1, y1, 0.75}}, {wobble=0.3}) end
end
scallops(-1.02, 0.34, 0.29, 0.25, 5, -1.1, 1.0, red_d, 0.10)
-- left socket: a newer bite, two arcs. Flesh gone ochre, darker up under the brow, the low wall still pale.
LK, LV = -0.42, -0.17
lobe(LK - 0.07, LV, 0.20, 0.19, flesh_o, 0.10); lobe(LK + 0.09, LV + 0.03, 0.17, 0.17, flesh_o, -0.05)
lobe(LK - 0.05, LV - 0.07, 0.19, 0.10, deep, 0.10); lobe(LK + 0.08, LV - 0.04, 0.15, 0.09, deep, -0.05)
lobe(LK + 0.03, LV + 0.115, 0.17, 0.035, flesh_b, 0.02); lobe(LK + 0.06, LV + 0.14, 0.11, 0.018, flesh, 0.02)
grooves(LK, LV + 0.03, 0.22, 0.12, 8, br_m)
scallops(LK, LV, 0.27, 0.21, 6, 3.5, 5.9, deep, 0.13)        -- upper teeth
scallops(LK + 0.02, LV + 0.01, 0.25, 0.185, 5, 0.5, 2.6, red_d, 0.12)   -- lower teeth
-- right socket: the old bite, sunk and black, drooping at the outer corner, its edge scalloped but gone soft
RK, RV = 0.36, -0.16
lobe(RK - 0.07, RV, 0.19, 0.20, br_d, 0.05); lobe(RK + 0.08, RV + 0.04, 0.18, 0.19, br_d, 0.22)
lobe(RK - 0.06, RV, 0.16, 0.17, deep, 0.05); lobe(RK + 0.07, RV + 0.04, 0.15, 0.16, deep, 0.22)
scallops(RK, RV, 0.265, 0.225, 6, 3.4, 6.0, deep, 0.12)
scallops(RK + 0.02, RV + 0.03, 0.25, 0.21, 5, 0.4, 2.7, br_d, 0.10)
grooves(RK, RV + 0.09, 0.20, 0.07, 6, br_m)
-- the nose: a small bite down to the core, and two pips in it
lobe(-0.03, 0.19, 0.105, 0.105, flesh_o, 0); lobe(-0.03, 0.15, 0.07, 0.05, br_d, 0)
scallops(-0.03, 0.19, 0.115, 0.115, 4, 3.6, 5.8, deep, 0.15)
for _, s in ipairs{-1, 1} do
  local x0, y0 = at(-0.03 + s * 0.022, 0.13); local x1, y1 = at(-0.03 + s * 0.05, 0.25)
  tt:reload(deep, 1); tt:gesture({{x0, y0, 0.45}, {(x0 + x1) / 2 + s * 2, (y0 + y1) / 2 + 4, 0.9}, {x1, y1, 0.95}}, {wobble=0.2})
end
-- the jaw: the skin split, and the tabs left standing across the split
function jaw(k) return 0.60 - 0.10 * k * k - 0.02 * k end
band = {}
for i = 0, 12 do local k = -0.50 + 1.12 * i / 12; local x, y = at(k, jaw(k)); band[#band + 1] = {x, y, 0.55 + 0.4 * i / 12} end
so:reload(deep, 1); so:gesture(band, {wobble=0.6})
band2 = {}
for i = 4, 12 do local k = -0.50 + 1.12 * i / 12; local x, y = at(k, jaw(k) + 0.04); band2[#band2 + 1] = {x, y, 0.5 + 0.45 * (i - 4) / 8} end
so:reload(deep, 1); so:gesture(band2, {wobble=0.8})
for i = 0, 11 do
  local k = -0.45 + i * 0.088
  local up, dn = 0.07 + 0.03 * rnd(), 0.045 + 0.03 * rnd() + 0.035 * i / 11
  local lean = (rnd() - 0.5) * 0.02 * (1 + i / 4)
  local x0, y0 = at(k + lean, jaw(k) - up); local x1, y1 = at(k + 0.004, jaw(k) + dn)
  tt:reload((i < 3) and dull or ((i % 2 == 0) and flesh_b or br_l), 1)
  tt:gesture({{x0, y0, 0.85}, {x1, y1, 0.8}}, {wobble=0.3 + 0.6 * i / 11})
end
-- the moment it gives up
hx, hy = at(0.70, jaw(0.70) + 0.05)
so:reload(deep, 1); so:gesture({{hx - 26, hy - 14, 0.9}, {hx + 4, hy - 2, 0.95}, {hx + 20, hy + 22, 0.9}}, {wobble=0.5})
so:reload(deep, 1); so:gesture({{hx - 22, hy + 6, 0.9}, {hx, hy + 18, 0.95}, {hx + 10, hy + 34, 0.8}}, {wobble=0.5})
tt:reload(wet, 1); tt:gesture({{hx - 12, hy + 2, 0.6}, {hx + 2, hy + 14, 0.7}}, {wobble=0.3})
tt:reload(br_l, 1); tt:gesture({{hx - 2, hy - 30, 0.8}, {hx + 30, hy - 14, 0.85}, {hx + 50, hy + 20, 0.8}, {hx + 52, hy + 56, 0.6}}, {wobble=0.7})
tm:reload(wet, 1); tm:gesture({{hx - 4, hy + 30, 0.8}, {hx - 7, hy + 70, 0.7}, {hx - 3, CY + RY * 1.0, 0.7}}, {wobble=0.5})
tt:reload(wet, 1); tt:gesture({{hx - 12, CY + RY * 1.03, 0.5}, {hx + 14, CY + RY * 1.035, 0.6}}, {wobble=0.3})
tm:reload(glint, 1); tm:touch(hx - 6, hy + 52, {pressure=0.7}); tm:touch(hx + 4, CY + RY * 1.03, {pressure=0.6}); tm:touch(hx - 6, hy + 8, {pressure=0.5})
-- the old skin sagging toward the tear
for i = 0, 5 do
  local v = -0.66 + i * 0.07
  if v < -0.44 then
    local a0, b0 = at(0.25, v + 0.02); local a1, b1 = at(0.55, v + 0.06); local a2, b2 = at(0.9, v)
    tm:reload(br_d, 1); tm:gesture({{a0, b0, 0.3}, {a1, b1, 0.55}, {a2, b2, 0.3}}, {wobble=1.3})
  end
end
for i = 0, 4 do
  local v = 0.12 + i * 0.075
  local a0, b0 = at(0.62, v); local a1, b1 = at(0.80, v + 0.035); local a2, b2 = at(0.95, v + 0.005)
  tm:reload(br_d, 1); tm:gesture({{a0, b0, 0.3}, {a1, b1, 0.55}, {a2, b2, 0.3}}, {wobble=1.3})
  tm:reload(br_l, 1); tm:gesture({{a0 + 8, b0 + 8, 0.25}, {a1, b1 + 8, 0.45}}, {wobble=1.0})
end
-- the light on the sound skin; the pit and the stalk
x0, y0 = at(-0.60, -0.64); x1, y1 = at(-0.67, -0.50); x2, y2 = at(-0.70, -0.40)
tt:reload(glint, 1); tt:gesture({{x0, y0, 0.3}, {x1, y1, 0.6}, {x2, y2, 0.25}}, {wobble=0.3})
px, py = at(0, -0.93)
so:reload(deep, 1); so:gesture({{px - 26, py + 4, 0.6}, {px, py + 9, 0.8}, {px + 26, py + 4, 0.6}}, {wobble=0.3})
tm:reload(deep, 1); tm:gesture({{px - 2, py + 8, 0.9}, {px + 6, py - 26, 0.9}, {px + 22, py - 58, 0.8}, {px + 30, py - 70, 0.6}}, {wobble=0.4})
tm:reload(deep, 1); tm:gesture({{px + 1, py + 8, 0.9}, {px + 9, py - 26, 0.9}, {px + 25, py - 58, 0.8}}, {wobble=0.4})
