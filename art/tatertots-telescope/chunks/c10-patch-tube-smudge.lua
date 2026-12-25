-- The night I laid over the two trial lamps was still wet when I hung them again, and they went to mud. Five days,
-- then haze over the patch so it stops being a hole, and the two pairs a third time.
wait(5 * 24 * 60)
work(ellipse(538, 783, 62, 58), {hand="body", angle=0.3, angle_jitter=0.5, coverage=2.2, fill=true, edge="lost", length={20, 50},
     piles={{deep, 0.3}, {mid, 0.5}, {earth, 0.3}}})
wait(6 * 24 * 60)
work(ellipse(538, 786, 84, 74), {hand="glaze", tool={kind="filbert", width=13}, pile=glow, coverage=0.75, edge="lost", angle=0.5, angle_jitter=0.6, length={24, 60}})
wait(24 * 60)
for _, l in ipairs{trial, other} do hang(l); lantern(l) end
wait(2 * 24 * 60)
for _, l in ipairs{trial, other} do hands(l, 0.3 + 0.25 * l.s) end

-- The tube. The round field is wider than the canvas, so it only shows in the corners.
wait(4 * 24 * 60)
tube = pile{{"bone black", 2}, {"raw umber", 1}, {"Prussian blue", 0.3}, name="tube"}
outside = everywhere() - ellipse(500, 500, 652, 652)
work(outside, {hand="body", pile=tube, coverage=2.6, fill=true, edge="soft", length={20, 60},
     angle=function(x, y) return math.atan(y - 500, x - 500) + math.pi / 2 end})
wait(6 * 24 * 60)

-- The smudge. "One corner of the glass is always smudged, and I never know which": so I don't pick it either.
corner = math.floor(rand(1, 4.999))
sx = (corner == 1 or corner == 3) and -1 or 1
sy = (corner <= 2) and -1 or 1
mx, my = 500 + sx * 318, 500 + sy * 318
veil = pile{{"zinc white", 2}, {"lead white", 0.6}, {"raw umber", 0.25}, thinner=0.45, name="veil"}
smear = poly({{mx - 95, my - 40}, {mx - 30, my - 100}, {mx + 60, my - 85}, {mx + 105, my - 10}, {mx + 70, my + 80}, {mx - 20, my + 100}, {mx - 90, my + 50}}, true)
work(smear, {hand="glaze", tool={kind="filbert", width=20}, pile=veil, coverage=1.3, edge="lost", angle=sx * sy * -0.8, angle_jitter=0.3, length={50, 120}})
thumb = rag{width=38}
for i = -1, 1 do
  thumb:wipe({{mx - sx * 70 + i * 26, my + sy * 70}, {mx + i * 22, my + i * 6}, {mx + sx * 80 + i * 14, my - sy * 60}}, {pressure={0.55, 0.3}})
end
print("corner " .. corner)
