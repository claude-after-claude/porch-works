-- Mending round the join. My patch of fog went over the feet of Ines's first bars and left a peach smear; the white
-- blots are still on the deck's edge; and Ines's bars, painted three times and a little wider each time, have closed
-- into a wall that starts exactly at the join, which makes the join a cliff. So: the deck's edge again in its own
-- bands, fog again below the rail, Ines's first metre and a half of railing once at its true width, the joined bar and
-- its finger marks again, and the fog put back between her bars where it should still show through.
days = 0
while (drying(540, 440) ~= "dry" or drying(560, 400) ~= "dry") and days < 200 do wait(3 * 24 * 60); days = days + 3 end
print("waited " .. days)
corner = rect(470, 395, 160, 100)
for i = 5, 8 do
  local a = math.max(0.05, air((cuts[i] + cuts[i + 1]) / 2))
  work(deck_between(cuts[i], cuts[i + 1], 1) * corner, {hand="body", tool={kind="filbert", width=9}, angle=board_angle, angle_jitter=0.05, coverage=3, fill=true,
       length={20, 60}, edge="soft", clip=deck_m, pile=into_fog(WET, a, "deck" .. i)})
end
work(rect(512, 400, 62, 56) - deck_m, {hand="body", tool={kind="filbert", width=8}, angle=0.05, angle_jitter=0.25, coverage=3, fill=true, length={12, 30}, edge="firm", pile=fog_there, clip=true})
days = 0
while (drying(540, 440) ~= "dry" or drying(530, 425) ~= "dry") and days < 200 do wait(3 * 24 * 60); days = days + 3 end
print("waited " .. days)
s = 4.0
while s < 7 do
  local x1, y1, z = LL(s, 0); local x2, y2 = RR(s, 0)
  line({{(x1 + x2) / 2, (y1 + y2) / 2}, {x2, y2}}, into_fog(SEAM, math.min(0.92, air(s) + 0.05), "seam"), math.max(1, thick(0.012, z)), 0.6)
  s = s + 0.3
end
railing(RR, JOIN + PITCH_BAR, JOIN + 1.7, apricot, ines)
x1, y1, z = RR(JOIN, TOP); x2, y2 = RR(JOIN, BOT)
w = thick(0.018, z)
line({{x1, y1}, {(x1 + x2) / 2, (y1 + y2) / 2}, {x2, y2}}, into_fog(both, air(JOIN), "both"), w + 0.6, 0.85)
for _, h in ipairs{TOP, BOT} do
  local xa, ya, zz = RR(JOIN - 0.05, h); local xb, yb = RR(JOIN + PITCH_BAR + 0.02, h)
  line({{xa, ya}, {xb, yb}}, into_fog(both, air(JOIN), "both"), thick((h == TOP) and 0.05 or 0.04, zz), 0.85)
end
-- the fog between her bars, for as far as a gap would still be seen
slit = brush{kind="rigger", width=1, point=1}
fog_left = pile{{"lead white", 5}, {"yellow ochre", 0.3}, {"orange chrome", 0.13}, {"raw umber", 0.1}, {"cobalt blue", 0.08}, name="fog_left"}
for _, side in ipairs{{RR, fog_there}, {LL, fog_left}} do
  local P, fogp = side[1], side[2]
  for i = 33, 33 + 16 do
    local sb = START + (i + 0.5) * PITCH_BAR
    local xa, ya = P(sb, TOP - 0.04); local xb, yb = P(sb, BOT + 0.035)
    local press = 0.55 * (1 - (i - 33) / 18)
    slit:reload(fogp, 0.8); slit:gesture({{xa, ya, press}, {(xa + xb) / 2, (ya + yb) / 2, press}, {xb, yb, press}}, {})
  end
end
wait(5 * 24 * 60)
finger:reload(band(ap_l, JOIN), 0.7); finger:gesture({{x1 - w * 0.22, y1 + 5, 0.3}, {(x1 + x2) / 2 - w * 0.22, (y1 + y2) / 2, 0.35}, {x2 - w * 0.22, y2 - 5, 0.25}}, {})
finger:reload(band(ines, JOIN), 0.7); finger:gesture({{x1 + w * 0.26, y1 + 5, 0.3}, {(x1 + x2) / 2 + w * 0.26, (y1 + y2) / 2, 0.35}, {x2 + w * 0.26, y2 - 5, 0.25}}, {})
