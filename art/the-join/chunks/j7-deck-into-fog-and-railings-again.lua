-- The deck stopped at a straight line with a dark smear above it: the veil was a light glaze on dark, and the blender
-- dragged the dark about. Paint its going-into-fog properly, as bands each mixed further toward the fog, wet into wet,
-- and soften the joins between bands with a blender worked across the boards. Then the far railings again in the
-- two oranges as remixed (a little wider, to cover the first ones), and the cables in shorter pieces so they stop
-- looking like beads.
days = 0
while (drying(160, 380) ~= "dry" or drying(300, 345) ~= "dry" or drying(480, 340) ~= "dry") and days < 200 do wait(3 * 24 * 60); days = days + 3 end
print("waited " .. days)
WET = {{"bone black", 2}, {"raw umber", 1.1}, {"cobalt blue", 0.5}, {"lead white", 0.2}}
function deck_between(s0, s1, inset)
  local pts, n = {}, 6
  for i = 0, n do local s = s0 + (s1 - s0) * i / n; local x, y = RR(s, 0); pts[#pts + 1] = {x - inset, y} end
  for i = n, 0, -1 do local s = s0 + (s1 - s0) * i / n; local x, y = LL(s, 0); pts[#pts + 1] = {x + inset, y} end
  return poly(pts, true)
end
for _, b in ipairs{{4.6, 6.2, 0.10}, {6.2, 7.8, 0.24}, {7.8, 9.4, 0.4}, {9.4, 11.2, 0.56}, {11.2, 13.2, 0.72}, {13.2, 15.5, 0.86}, {15.5, 19, 0.95}} do
  work(deck_between(b[1], b[2], 0), {hand="body", tool={kind="filbert", width=10}, angle=-0.06, angle_jitter=0.06, coverage=3, fill=true, length={30, 90}, edge="soft",
       pile=into_fog(WET, b[3], "wet" .. math.floor(b[3] * 100))})
end
blend(deck_between(4.2, 19, 3), {angle=1.45})
days = 0
while (drying(330, 400) ~= "dry" or drying(300, 330) ~= "dry") and days < 200 do wait(3 * 24 * 60); days = days + 3 end
print("waited " .. days)
iron = banded(IRON, "iron_")
WIDER = 1.2
function thick(metres, z) return WIDER * F * metres / z end
railing(LL, 2.6, 30, apricot_sh, ines_sh)
railing(RR, JOIN + PITCH_BAR, 30, apricot, ines)
WIDER = 1
for _, side in ipairs{1, -1} do
  local s = 4.5
  while s < 27 do
    local pts = {}
    for i = 0, 3 do local q = s + i * 0.25; local x, y = proj(q, -K * q * q + side * (DECK / 2 + 0.4), cable_h(q)); pts[#pts + 1] = {x, y} end
    local _, _, z = proj(s, -K * s * s + side * (DECK / 2 + 0.4), cable_h(s))
    if air(s) < 0.97 then line(pts, band(iron, s + 2), thick(0.085, z), 0.85) end
    s = s + 0.5
  end
end
