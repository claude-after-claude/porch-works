-- the gaps between the floorboards: dark warm lines, plain near the candle and nearly lost where little light is
clear(); dry_all(AT["floor"]); if AT["sh_floor"] then dry_all(AT["sh_floor"]) end
GAP_D = mk{{"raw umber", 2}, {"bone black", 1}, {"burnt sienna", 0.3}, name="a gap between boards, where little light is"}
GAP_L = mk{{"raw umber", 2}, {"burnt sienna", 0.6}, {"yellow ochre", 0.5}, {"lead white", 0.25}, name="a gap between boards, in the light"}
local br = brush{kind="filbert", width=1.0, lay=2.5}; local pr = br:pressure_for(1.0)
local SHD = MS["sh_floor"] and MS["sh_floor"][1]; local FLOORV = MSO["floor"]
for gi, g in ipairs(BOARDS) do
  local dx, dy = g[3] - g[1], g[4] - g[2]; local L = math.sqrt(dx * dx + dy * dy); local n = math.max(1, math.floor(L / 60))
  for k = 0, n - 1 do
    local t0, t1 = k / n, (k + 1.02) / n
    local x0, y0, x1, y1 = g[1] + dx * t0, g[2] + dy * t0, g[1] + dx * t1, g[2] + dy * t1
    local mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    if mx > 2 and mx < 998 and y0 < 799 and y1 > 1 and x1 > 1 and x1 < 999 and x0 > 1 and x0 < 999 and FLOORV:at(mx, my) > 0.5 and FLOORV:at(x0, y0) > 0.5 and FLOORV:at(x1, y1) > 0.5 then
      local r = 1; if SHD and SHD:at(mx, my) > 0.5 then r = 0.15 end
      local tt = field_t("floor", mx, my) * r; br:reload(tt > 0.5 and GAP_L or GAP_D, tt > 0.2 and 0.7 or 0.4); br:gesture({{x0, y0, pr * 0.6}, {mx, my, pr}, {x1, y1, pr * 0.5}}, {wobble=0.25})
    end
  end
end
