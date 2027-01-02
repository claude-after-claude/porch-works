-- The glaze ran up into the piano where the boards meet, and left the floor in stripes that read as boards. Keep the
-- stripes. Six days, then the piano's foot again, the seams between boards, and what is down there: the pedals, the
-- little brass wheels, and to the right of each wheel the dent where it stood until yesterday.
wait(6 * 24 * 60)
work(rect(PL, 300, PR - PL, GAP - 300), {hand="broad", angle=1.54, angle_jitter=0.05, coverage=2.6, fill=true, length={60, 150}, edge="firm",
     piles={{walnut, function(x, y) return clamp(1 - (x - PL) / 700, 0.2, 1) end}, {ebony, function(x, y) return clamp((x - PL) / 600, 0.25, 1) end}}})
work(rect(PL + 3, GAP - 1, PR - PL - 6, FY - GAP + 1), {hand="body", pile=ebony, angle=0, angle_jitter=0.08, coverage=2.8, fill=true, length={30, 80}, clip=true})

seam = pile{{"raw umber", 2}, {"bone black", 1}, {"burnt sienna", 0.4}, medium=0.3, name="seam"}
fine = brush{kind="rigger", width=2.2, point=1}
function on_floor(X, y) return 500 + X * (y - HY) / EYE, y end
for k = -9, 9 do
  local X = k * 9 + 2.5
  local pts = {}
  for _, y in ipairs{FY + 1, 520, 580, 660, 760} do
    local x = on_floor(X, y)
    pts[#pts + 1] = {x, y, clamp(0.12 + (y - FY) / 330, 0.12, 0.95)}
  end
  if pts[2][1] > -200 and pts[2][1] < 1200 then fine:reload(seam, 0.8); fine:gesture(pts, {wobble=0.6}) end
end

-- the rail along the piano's foot catching a little light, and the dark line of its underside
rail = pile{{"Mars brown", 1}, {"raw sienna", 1}, {"lead white", 0.35}, name="rail"}
fine:reload(rail, 0.7)
fine:stroke({{PL + 6, GAP - 21}, {300, GAP - 20.5}, {560, GAP - 21}, {PR - 6, GAP - 20.5}}, {pressure=0.35})

brass   = pile{{"yellow ochre", 2}, {"raw sienna", 1}, {"orange chrome", 0.3}, {"lead white", 0.4}, name="brass"}
brass_d = pile{{"raw sienna", 1.5}, {"raw umber", 1.2}, {"yellow ochre", 0.5}, name="brass_d"}
glint   = pile{{"lead white", 3}, {"lead-tin yellow", 1}, name="glint"}
small = brush("round", 9)
-- pedals: two brass tongues coming out of the foot of the piano and down toward me
for _, X in ipairs{-10.5, 2.5} do
  local px = sx(X, 104)
  small:reload(brass_d, 0.9); small:stroke({{px, GAP - 3}, {px + 0.5, GAP + 9}, {px, GAP + 19}}, {pressure={0.55, 0.9}})
  small:reload(brass, 0.9);   small:stroke({{px - 1.5, GAP + 1}, {px - 1.5, GAP + 16}}, {pressure={0.3, 0.6}})
  fine:reload(glint, 0.8);    fine:stroke({{px - 3, GAP + 11}, {px - 2.5, GAP + 18}}, {pressure=0.5})
end
-- wheels: a fork and a brass wheel under each front corner
wheels = {sx(-70, PIANO_D), sx(62, PIANO_D)}
for _, wx in ipairs(wheels) do
  local wy = FY - 10.5
  fine:reload(brass_d, 0.9); fine:stroke({{wx - 6, GAP - 1}, {wx - 6.5, wy}}, {pressure=0.7}); fine:stroke({{wx - 8, GAP}, {wx + 8, GAP}}, {pressure=0.7})
  local w = brush("round", 19); w:load(brass_d, 0.9); w:touch(wx, wy, {pressure=0.9})
  local w2 = brush("round", 13); w2:load(brass, 0.9); w2:touch(wx - 1.5, wy - 1, {pressure=0.85})
  fine:reload(glint, 0.9); fine:stroke({{wx - 5.5, wy - 5}, {wx - 7, wy - 1}}, {pressure=0.6})
  fine:reload(seam, 0.8); fine:stroke({{wx - 8, FY + 1.5}, {wx + 10, FY + 1.5}}, {pressure=0.5})      -- its shadow on the board
end
-- dents: to the right of each wheel. A rim pressed dark on the near side, a pale clean middle.
pale = pile{{"lead white", 2.5}, {"yellow ochre", 1}, {"raw sienna", 0.4}, name="pale"}
dents = {}
for _, wx in ipairs(wheels) do
  local dx, dy = wx + 37, FY + 4.5
  dents[#dents + 1] = {dx, dy}
  local p = brush("round", 7); p:load(pale, 0.9)
  p:touch(dx, dy, {pressure=0.8, drag={9, 0}}); p:touch(dx - 6, dy, {pressure=0.8, drag={7, 0}})
  fine:reload(seam, 0.8)
  fine:gesture({{dx - 14, dy - 0.5, 0.3}, {dx - 8, dy + 3.2, 0.6}, {dx + 2, dy + 4, 0.65}, {dx + 12, dy + 3, 0.55}, {dx + 17, dy, 0.25}}, {})
  fine:reload(wood_dark, 0.5)
  fine:gesture({{dx - 13, dy - 1.5, 0.2}, {dx, dy - 3.6, 0.35}, {dx + 15, dy - 1.5, 0.2}}, {})
end
