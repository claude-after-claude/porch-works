-- Still wet under there: bone black in three coats. Wait until it is dry to the touch, however long, then the wheels.
days = 0
while drying(wheels[1], FY - 13) ~= "dry" and days < 120 do wait(3 * 24 * 60); days = days + 3 end
print("waited " .. days .. " days; now " .. drying(wheels[1], FY - 13) .. ", pedal " .. drying(sx(2.5, 104), GAP + 8))
for i, wx in ipairs(wheels) do
  local wy = FY - 13
  local w = brush("round", 27); w:load(brass_d, 1); w:touch(wx, wy, {pressure=0.95})
  fine:reload(brass_d, 1); fine:stroke({{wx - 9, GAP - 2}, {wx - 9.5, wy + 2}}, {pressure=0.9}); fine:stroke({{wx - 11, GAP - 1}, {wx + 11, GAP - 1}}, {pressure=0.9})
  local w2 = brush("round", 18); w2:load(brass, 1); w2:touch(wx - 2, wy - 1.5, {pressure=0.9})
  fine:reload(glint, 1); fine:gesture({{wx - 8.5, wy - 6, 0.5}, {wx - 10.5, wy - 1, 0.7}, {wx - 9, wy + 4, 0.4}}, {})
  fine:reload(ebony, 0.8); fine:touch(wx + 1, wy + 1, {pressure=0.7})
end
for _, X in ipairs{-10.5, 2.5} do
  local px = sx(X, 104)
  local pl = brush("round", 9); pl:load(brass, 1)
  pl:stroke({{px - 1, GAP - 3}, {px - 1, GAP + 20}}, {pressure={0.5, 0.9}})
  fine:reload(glint, 0.9); fine:stroke({{px - 3.5, GAP + 9}, {px - 3, GAP + 20}}, {pressure=0.6})
end
