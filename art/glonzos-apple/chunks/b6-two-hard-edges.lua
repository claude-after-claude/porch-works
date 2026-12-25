-- Two hard edges of my own making: the top of the red I laid over the scratches, and the strip of table I repainted.
for n = 1, 46 do
  local k = -0.95 + 0.52 * rnd()
  local v0 = 0.08 + 0.22 * rnd()
  stroke(sb, k, v0, v0 + 0.22 + 0.2 * rnd(), (rnd() < 0.55) and red_m or ((rnd() < 0.5) and red_l or red_d), 0.6 + 0.25 * rnd(), 0.5)
end
eb = brush{kind="filbert", width=28, lay=2}
for _, yy in ipairs{0.807, 0.892} do
  for i = 0, 5 do
    local x = W * (0.28 + i * 0.125)
    eb:reload((yy < 0.85 and x > W * 0.5 and x < W * 0.9) and tab_d or tab_l, 1)
    eb:gesture({{x - 10, H * yy - 7 + 14 * rnd(), 0.5}, {x + 60, H * yy - 7 + 14 * rnd(), 0.7}, {x + 135, H * yy - 7 + 14 * rnd(), 0.5}}, {wobble=1.2})
  end
end
