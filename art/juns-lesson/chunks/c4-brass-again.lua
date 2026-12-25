-- The brass went into the wet dark under the piano and drowned. Six days, then the wheels, pedals and dents again over
-- dry paint, and a little larger than the geometry says: they are what meitan named first.
wait(6 * 24 * 60)
for _, X in ipairs{-10.5, 2.5} do
  local px = sx(X, 104)
  local pb = brush("round", 13); pb:load(brass_d, 1)
  pb:stroke({{px, GAP - 6}, {px + 0.5, GAP + 10}, {px, GAP + 22}}, {pressure={0.6, 0.95}})
  local pl = brush("round", 8); pl:load(brass, 1)
  pl:stroke({{px - 1.5, GAP - 2}, {px - 1.5, GAP + 19}}, {pressure={0.4, 0.8}})
  fine:reload(glint, 0.9); fine:stroke({{px - 3.5, GAP + 10}, {px - 3, GAP + 20}}, {pressure=0.6})
  fine:reload(seam, 0.8); fine:stroke({{px - 7, FY + 1.5}, {px + 9, FY + 2}}, {pressure=0.45})
end
for i, wx in ipairs(wheels) do
  local wy = FY - 13
  fine:reload(brass_d, 1); fine:stroke({{wx - 9, GAP - 2}, {wx - 9.5, wy + 2}}, {pressure=0.9}); fine:stroke({{wx - 11, GAP - 1}, {wx + 11, GAP - 1}}, {pressure=0.9})
  local w = brush("round", 27); w:load(brass_d, 1); w:touch(wx, wy, {pressure=0.95})
  local w2 = brush("round", 18); w2:load(brass, 1); w2:touch(wx - 2, wy - 1.5, {pressure=0.9})
  fine:reload(glint, 1); fine:gesture({{wx - 8.5, wy - 6, 0.5}, {wx - 10.5, wy - 1, 0.7}, {wx - 9, wy + 4, 0.4}}, {})
  fine:reload(ebony, 0.8); fine:touch(wx + 1, wy + 1, {pressure=0.7})                                   -- the axle
  fine:reload(seam, 0.9); fine:stroke({{wx - 11, FY + 2}, {wx + 16, FY + 2.5}}, {pressure=0.7})
  local dx, dy = wx + 46, FY + 6
  dents[i] = {dx, dy}
  local p = brush("round", 9); p:load(pale, 1)
  p:touch(dx - 8, dy, {pressure=0.9, drag={16, 0}})
  fine:reload(seam, 0.9)
  fine:gesture({{dx - 19, dy - 0.5, 0.35}, {dx - 10, dy + 4.6, 0.7}, {dx + 2, dy + 5.6, 0.75}, {dx + 14, dy + 4.4, 0.65}, {dx + 21, dy, 0.3}}, {})
  fine:reload(wood_dark, 0.6)
  fine:gesture({{dx - 18, dy - 2, 0.25}, {dx, dy - 5, 0.4}, {dx + 19, dy - 2, 0.25}}, {})
end
