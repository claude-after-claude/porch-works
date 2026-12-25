-- The face drowned: the fruit was still wet under it ("open", "setting") and a touch of a big round brush leaves
-- almost nothing. So: wait until the fruit is really dry, and build the sockets from loaded strokes laid side by
-- side, as the fruit itself was built.
for i = 1, 40 do
  if drying(CX - 120, CY - 60) == "dry" and drying(CX + 110, CY - 60) == "dry" and drying(CX, CY + 170) == "dry" then break end
  wait(3 * 24 * 60)
end
print("dry?", drying(CX - 120, CY - 60), drying(CX + 110, CY - 60), drying(CX, CY + 170))
-- the two bars on the table become one soft shadow
function shade2(x, y) local dx, dy = (x - W * 0.70) / (W * 0.30), (y - H * 0.832) / (H * 0.034); return clamp(1.3 - math.sqrt(dx * dx + dy * dy), 0, 1) end
strip = rect(W * 0.28, H * 0.807, W * 0.72, H * 0.085)
work(strip, {hand="broad", angle=0.03, angle_jitter=0.1, coverage=2.2, fill=true, clip=strip, length={50, 140},
     piles={{tab_l, function(x, y) return clamp(1 - shade2(x, y), 0, 1) end}, {tab_d, function(x, y) return shade2(x, y) end}}})
-- the scratches at the lower left go back under red
for i = 0, 9 do local k = -0.93 + i * 0.055; stroke(sb, k, 0.28, 0.93, (i < 5) and red_d or red_m, 0.8, 0.4) end
so = brush{kind="filbert", width=17, lay=2.5}
function socket(k0, v0, a, c, p, droop)
  local rows = 15
  for r = 0, rows do
    local t = -1 + 2 * r / rows
    local half = a * math.sqrt(math.max(1 - t * t, 0.02))
    local v = v0 + c * t
    local x0, y0 = at(k0 - half, v + droop * 0.5); local x1, y1 = at(k0, v); local x2, y2 = at(k0 + half, v + droop)
    so:reload(p, 1); so:gesture({{x0, y0, 0.9}, {x1, y1, 0.95}, {x2, y2, 0.9}}, {wobble=0.5})
  end
end
-- left: a ring of bruised skin, the dark of the bite, and the lower wall still pale
socket(-0.41, -0.17, 0.26, 0.26, red_d, 0.0)
socket(-0.41, -0.17, 0.22, 0.22, deep, 0.0)
for r = 0, 5 do
  local v = -0.06 + r * 0.028
  local half = 0.17 * math.sqrt(math.max(1 - ((v + 0.17) / 0.22) ^ 2, 0.02))
  local x0, y0 = at(-0.41 - half * 0.5, v); local x1, y1 = at(-0.41 + half * 0.9, v - 0.01)
  so:reload((r < 3) and flesh_b or flesh, 1); so:gesture({{x0, y0, 0.7}, {x1, y1, 0.85}}, {wobble=0.4})
end
tm = brush{kind="round", width=6, lay=2}
for i = 0, 5 do local k = -0.50 + i * 0.05; local x0, y0 = at(k, -0.065); local x1, y1 = at(k + 0.004, 0.04)
  tm:reload(br_m, 1); tm:gesture({{x0, y0, 0.6}, {x1, y1, 0.5}}, {wobble=0.2}) end
-- right: old, sunk, drooping at its outer corner
socket(0.36, -0.16, 0.25, 0.27, br_d, 0.05)
socket(0.36, -0.15, 0.21, 0.23, deep, 0.05)
x0, y0 = at(0.30, 0.03); x1, y1 = at(0.46, 0.06)
so:reload(br_m, 1); so:gesture({{x0, y0, 0.5}, {x1, y1, 0.6}}, {wobble=0.6})
-- nose
x0, y0 = at(-0.03, 0.10); x1, y1 = at(-0.10, 0.27)
so:reload(deep, 1); so:gesture({{x0, y0, 0.6}, {(x0 + x1) / 2 - 2, (y0 + y1) / 2, 0.9}, {x1, y1, 0.95}}, {wobble=0.3})
x0, y0 = at(-0.01, 0.10); x1, y1 = at(0.05, 0.27)
so:reload(deep, 1); so:gesture({{x0, y0, 0.6}, {(x0 + x1) / 2 + 2, (y0 + y1) / 2, 0.9}, {x1, y1, 0.95}}, {wobble=0.3})
-- the jaw: a dark split, and the tabs of skin left standing across it as teeth
band = {}
for i = 0, 12 do local k = -0.52 + 1.14 * i / 12; local x, y = at(k, jaw(k)); band[#band + 1] = {x, y, 0.55 + 0.4 * i / 12} end
so:reload(deep, 1); so:gesture(band, {wobble=0.6})
band2 = {}
for i = 4, 12 do local k = -0.52 + 1.14 * i / 12; local x, y = at(k, jaw(k) + 0.04); band2[#band2 + 1] = {x, y, 0.5 + 0.45 * (i - 4) / 8} end
so:reload(deep, 1); so:gesture(band2, {wobble=0.8})
tt = brush{kind="filbert", width=11, lay=2.5}
for i = 0, 11 do
  local k = -0.47 + i * 0.088
  local up, dn = 0.075 + 0.02 * rnd(), 0.05 + 0.03 * rnd() + 0.03 * i / 11
  local x0, y0 = at(k, jaw(k) - up); local x1, y1 = at(k + 0.004, jaw(k) + dn)
  tt:reload((i < 4) and flesh_b or ((i % 2 == 0) and flesh_b or br_l), 1)
  tt:gesture({{x0, y0, 0.85}, {x1, y1, 0.8}}, {wobble=0.3 + 0.5 * i / 11})
end
-- the tear again, on dry paint: the hole, the flap, the run
hx, hy = at(0.70, jaw(0.70) + 0.05)
so:reload(deep, 1); so:gesture({{hx - 26, hy - 14, 0.9}, {hx + 4, hy - 2, 0.95}, {hx + 20, hy + 22, 0.9}}, {wobble=0.5})
so:reload(deep, 1); so:gesture({{hx - 22, hy + 6, 0.9}, {hx, hy + 18, 0.95}, {hx + 10, hy + 34, 0.8}}, {wobble=0.5})
tt:reload(wet, 1); tt:gesture({{hx - 12, hy + 2, 0.6}, {hx + 2, hy + 14, 0.7}}, {wobble=0.3})
tt:reload(br_l, 1); tt:gesture({{hx - 2, hy - 30, 0.8}, {hx + 30, hy - 14, 0.85}, {hx + 50, hy + 20, 0.8}, {hx + 52, hy + 56, 0.6}}, {wobble=0.7})
tm:reload(wet, 1); tm:gesture({{hx - 4, hy + 30, 0.8}, {hx - 7, hy + 70, 0.7}, {hx - 3, CY + RY * 1.0, 0.7}}, {wobble=0.5})
tt:reload(wet, 1); tt:gesture({{hx - 12, CY + RY * 1.025, 0.5}, {hx + 14, CY + RY * 1.03, 0.6}}, {wobble=0.3})
tm:reload(glint, 1); tm:touch(hx - 6, hy + 52, {pressure=0.7}); tm:touch(hx + 4, CY + RY * 1.026, {pressure=0.6}); tm:touch(hx - 6, hy + 8, {pressure=0.5})
