-- The two halves of each longitude met on one line across the middle. Strokes across it, wet into wet.
-- And the bar under the fruit: table colour worked into its ends so it becomes a shadow and not a shelf.
for n = 1, 70 do
  local k = -0.97 + 1.94 * rnd()
  local v0 = -0.24 + 0.2 * rnd()
  stroke(sb, k, v0, v0 + 0.3 + 0.15 * rnd(), choose(k, v0 + 0.15, 0.3), 0.6 + 0.25 * rnd(), 0.5 + 2 * clamp(decay(k, 0) - 0.45, 0, 0.55))
end
tb = brush{kind="filbert", width=24, lay=2}
tb:reload(tab_l, 1); tb:gesture({{CX - W * 0.20, CY + RY * 1.03, 0.7}, {CX - W * 0.10, CY + RY * 1.028, 0.8}, {CX - W * 0.03, CY + RY * 1.032, 0.5}}, {wobble=0.5})
tb:reload(tab_d, 1); tb:gesture({{CX + W * 0.10, CY + RY * 1.035, 0.5}, {CX + W * 0.24, CY + RY * 1.05, 0.7}, {CX + W * 0.40, CY + RY * 1.07, 0.5}}, {wobble=0.8})
tb:reload(tab_d, 1); tb:gesture({{CX + W * 0.16, CY + RY * 1.09, 0.4}, {CX + W * 0.30, CY + RY * 1.11, 0.6}, {CX + W * 0.44, CY + RY * 1.12, 0.4}}, {wobble=0.8})
wait(9 * 24 * 60)
print("fruit dry?", drying(CX - 100, CY), drying(CX + 150, CY + 120))
