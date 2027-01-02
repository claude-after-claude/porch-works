-- The old rail shows through the new sky as a grey ghost just above the new one. One more stroke, a
-- little higher, makes it a single thicker rail.
timber = pile{{"bone black", 2}, {"raw umber", 1.5}, {"ultramarine blue", 0.4}, medium=0.3, name="timber"}
local mid = brush("flat", 24)
for i = 0, 2 do
  local a, c = i / 3 - (i > 0 and 0.03 or 0), (i + 1) / 3
  local f = function(t) return -8 + 312 * t, 555 - 6 * t + 4 * math.sin(math.pi * t) end
  local ax, ay = f(a); local mx, my = f((a + c) / 2); local cx, cy = f(c)
  mid:load(timber, 1.0); mid:gesture({{ax, ay, 0.9}, {mx, my, 0.9}, {cx, cy, 0.85}}, {wobble=3})
end
