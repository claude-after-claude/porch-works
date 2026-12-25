-- THE WINDOWS: the night in them. The far one stands in the canvas's shadow, behind the coat's collar. Their frames;
-- the door to the landing, shut; the row of small pictures on the far wall, one for each sitting, hardly seen.
clear(); dry_all(AT["walle"]); dry_all(AT["walln"])
FRAMEP = ladder("wood", 0.10, "a window's frame"); DOORP = ladder("wood", 0.09, "the door to the landing"); DOORP2 = ladder("wood", 0.13, "the door, a little lighter")
if MSO["frame"] then lay(MSO["frame"] * NOF, FRAMEP, {w=3, angle=UP, length={16, 50}, at=AT["walle"]}) end
lay(MSO["window"] * NOF, NIGHT0, {w=8, angle=UP, jitter=0.3, length={20, 60}, mj=0.06, piles={{NIGHT0, 1}, {NIGHT1, 0.45}}, at=AT["walle"]})
if MSO["door"] then lay(MSO["door"] * NOF, DOORP, {w=8, angle=UP, jitter=0.1, length={30, 90}, mj=0.04, piles={{DOORP, 1}, {DOORP2, 0.5}}, at=AT["walln"]}) end
SITF = ladder("wood", 0.035, "a small picture's frame")
SITC = {ladder("coat3", 0.17, "a small picture, red"), ladder("night", 0.07, "a small picture, blue"), ladder("wood", 0.08, "a small picture, ochre"), ladder("wood", 0.11, "a small picture, pale"), ladder("plaster", 0.03, "a small picture, dark")}
SIT_AT = {}
for i, s in ipairs(SITTINGS) do
  local cx, cy = (s[1] + s[3]) / 2, (s[2] + s[4]) / 2
  if NOF:at(cx, cy) > 0.5 and cx > 3 then
    lay(rect(s[1], s[2], s[3] - s[1], s[4] - s[2]) * NOF, SITF, {w=3, angle=0, length={6, 16}, passes=1}); SIT_AT[#SIT_AT + 1] = {cx, cy}
  end
end
dry_all(SIT_AT)
for i, s in ipairs(SITTINGS) do
  local cx, cy = (s[1] + s[3]) / 2, (s[2] + s[4]) / 2; local w, h = s[3] - s[1], s[4] - s[2]
  if NOF:at(cx, cy) > 0.5 and cx > 3 then
    lay(rect(s[1] + w * 0.16, s[2] + h * 0.12, w * 0.68, h * 0.76) * NOF, SITC[(i * 3) % 5 + 1], {w=2.4, angle=0, length={4, 12}, passes=1})
    lay(rect(s[1] + w * 0.16, s[2] + h * (0.2 + 0.1 * (i % 4)), w * 0.68, h * 0.3) * NOF, SITC[(i * 2 + 1) % 5 + 1], {w=2, angle=0, length={4, 10}, passes=1})
  end
end
