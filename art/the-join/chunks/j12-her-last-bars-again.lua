-- The square of fog I put below the join went over the feet of the girl's last five bars. No more patches: her last
-- seven bars and both rails from there to the join again, as they were, then the joined bar and the finger marks.
days = 0
while (drying(563, 430) ~= "dry" or drying(560, 400) ~= "dry") and days < 200 do wait(3 * 24 * 60); days = days + 3 end
print("waited " .. days)
k = 0
s = JOIN - 0.11
while s > JOIN - 0.8 do
  for _, h in ipairs{TOP, BOT} do
    local xa, ya, zz = RR(s, h); local xb, yb = RR(s + 0.13, h)
    k = k + 1
    line({{xa, ya}, {xb, yb}}, one_of(s, k), thick((h == TOP) and 0.05 or 0.04, zz), 0.85)
  end
  s = s - 0.105
end
for i = 32, 26, -1 do
  local sb = START + i * PITCH_BAR
  local xa, ya, zz = RR(sb, TOP); local xb, yb = RR(sb, BOT)
  local ww = thick(0.018, zz)
  line({{xa, ya}, {(xa + xb) / 2, (ya + yb) / 2}, {xb, yb}}, one_of(sb, i), ww, 0.85)
end
line({{x1, y1}, {(x1 + x2) / 2, (y1 + y2) / 2}, {x2, y2}}, into_fog(both, air(JOIN), "both"), w + 0.6, 0.85)
for _, h in ipairs{TOP, BOT} do
  local xa, ya, zz = RR(JOIN - 0.05, h); local xb, yb = RR(JOIN + PITCH_BAR + 0.02, h)
  line({{xa, ya}, {xb, yb}}, into_fog(both, air(JOIN), "both"), thick((h == TOP) and 0.05 or 0.04, zz), 0.85)
end
wait(5 * 24 * 60)
finger:reload(band(ap_l, JOIN), 0.7); finger:gesture({{x1 - w * 0.22, y1 + 5, 0.3}, {(x1 + x2) / 2 - w * 0.22, (y1 + y2) / 2, 0.35}, {x2 - w * 0.22, y2 - 5, 0.25}}, {})
finger:reload(band(ines, JOIN), 0.7); finger:gesture({{x1 + w * 0.26, y1 + 5, 0.3}, {(x1 + x2) / 2 + w * 0.26, (y1 + y2) / 2, 0.35}, {x2 + w * 0.26, y2 - 5, 0.25}}, {})
