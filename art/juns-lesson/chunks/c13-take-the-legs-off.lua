-- Two table legs with pompoms. No calf, no ankle, no foot, and where they hang the feet would cover the cat's face.
-- Scrape them off while they are wet, let the rest dry, and give the piano back its dark there.
k = knife{width=52}
for _, cx in ipairs{LX, RX} do
  for _, dx in ipairs{-22, 22, 0} do k:scrape({{cx + dx, 70}, {cx + dx, 200}, {cx + dx, 330}, {cx + dx, 440}}, {pressure=1}); k:wipe() end
end
wait(8 * 24 * 60)
for _, cx in ipairs{LX, RX} do
  work(rect(cx - 62, 60, 124, 392), {hand="broad", tool={kind="filbert", width=20}, angle=1.54, angle_jitter=0.05, coverage=3, fill=true, length={60, 150}, edge="lost",
       piles={{walnut, function(x, y) return clamp(1 - (x - PL) / 700, 0.2, 1) * ((y < 300) and 1 or 0.6) end}, {ebony, function(x, y) return clamp((x - PL) / 600, 0.25, 1) + ((y < 170) and 0.5 or 0) end}}})
end
days = 0
while (drying(LX, 250) ~= "dry" or drying(RX, 250) ~= "dry") and days < 150 do wait(3 * 24 * 60); days = days + 3 end
print("waited " .. days)
