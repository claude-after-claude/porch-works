-- the gaps between the boards, each in the tone of the boards it crosses, a step down
clear(); dry_all(BOARD_AT); dry_all(AT["shadow"])
local br = brush{kind="filbert", width=1.0, lay=2.5}; local pr = br:pressure_for(1.0)
local SHD = MS["shadow"][1]
for gi, g in ipairs(GAPS) do
  local dx, dy = g[3] - g[1], g[4] - g[2]; local L = math.sqrt(dx * dx + dy * dy); local n = math.max(1, math.floor(L / 105))
  for k = 0, n - 1 do
    local t0, t1 = k / n, (k + 1.02) / n
    local x0, y0, x1, y1 = g[1] + dx * t0, g[2] + dy * t0, g[1] + dx * t1, g[2] + dy * t1
    local mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    if mx > 2 and mx < 998 and y1 < 799 and x1 > 1 and x1 < 999 and x0 > 1 and x0 < 999 and BOARDS:at(mx, my) > 0.5 and BOARDS:at(x0, y0) > 0.5 and BOARDS:at(x1, y1) > 0.5 then
      local t = floor_t(mx, my); if SHD:at(mx, my) > 0.5 then t = FNT + (t - FNT) * 0.3 end
      local pi = 1
      for i = 1, #BT do if t >= (BT[i] + (BT[i - 1] or BT[i])) / 2 then pi = i end end
      br:reload(GP[pi], 0.7); br:gesture({{x0, y0, pr * 0.6}, {mx, my, pr}, {x1, y1, pr * 0.5}}, {wobble=0.25})
    end
  end
end
