-- A day for the haze to set. Then, far to near: a warm breath at each steady lamp, the two strings, the clock, the lamp.
-- Every steady lamp is one touch from the same pile with the same brush. They are meant to be alike.
wait(24 * 60)
warmth = pile{{"Naples yellow", 2}, {"orange chrome", 0.55}, {"lead white", 0.5}, medium=0.4, name="warmth"}
lamp   = pile{{"lead-tin yellow", 2}, {"lead white", 1.7}, {"cadmium yellow", 0.7}, name="lamp"}
face   = pile{{"lead white", 3}, {"yellow ochre", 0.5}, {"raw umber", 0.35}, name="face"}
face_dim = pile{{"lead white", 1.3}, {"raw umber", 1}, {"Prussian blue", 0.5}, name="face_dim"}
cord   = pile{{"raw umber", 1}, {"lead white", 0.7}, {"Prussian blue", 0.35}, medium=0.3, name="cord"}
ink    = pile{{"bone black", 1}, {"raw umber", 0.4}, medium=0.3, name="ink"}
glass  = pile{{"Prussian blue", 0.6}, {"raw umber", 0.9}, {"lead white", 0.9}, name="glass"}
line = brush{kind="rigger", width=1.6, point=1}
function clock_at(l) return l.x + l.side * 31 * l.s, l.y + 7 * l.s, 10.5 * l.s end
for _, l in ipairs(lights) do
  local s = l.s
  local cx, cy, r = clock_at(l)
  if l.kind == "steady" then
    local w = brush("round", 30 * s); w:load(warmth, 0.5)
    w:touch(l.x, l.y + 2 * s, {pressure=0.4})
  end
  line:reload(cord, 0.6)
  line:gesture({{l.x, l.y - 46 * s, 0.25}, {l.x + 0.6 * s, l.y - 28 * s, 0.3}, {l.x, l.y - 9 * s, 0.3}}, {wobble=0.4 * s})
  line:gesture({{cx, cy - r - 30 * s, 0.25}, {cx - 0.5 * s, cy - r - 14 * s, 0.3}, {cx, cy - r, 0.3}}, {wobble=0.4 * s})
  local f = brush("round", 2.1 * r); f:load((l.kind == "dark") and face_dim or face, 0.9)
  f:touch(cx, cy, {pressure=0.9})
  if l.kind == "steady" then
    local b = brush{kind="round", width=13 * s, lay=3}; b:load(lamp, 1)
    b:touch(l.x, l.y, {pressure=0.85, drag={0, 4 * s}})
    line:reload(ink, 0.7)
    line:stroke({{l.x - 7 * s, l.y - 8.5 * s}, {l.x + 7 * s, l.y - 8.5 * s}}, {pressure=0.5})
  end
end
