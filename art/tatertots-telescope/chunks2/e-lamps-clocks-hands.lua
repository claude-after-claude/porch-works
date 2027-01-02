wait(2 * 24 * 60)
lamp_body = pile{{"Naples yellow", 2}, {"orange chrome", 0.55}, {"lead-tin yellow", 0.7}, {"lead white", 0.4}, name="lamp_body"}
hot    = pile{{"lead white", 3}, {"lead-tin yellow", 1}, name="hot"}
face   = pile{{"lead white", 3}, {"yellow ochre", 0.6}, {"raw umber", 0.4}, name="face"}
clockface = pile{{"lead white", 2}, {"yellow ochre", 1.1}, {"raw umber", 0.7}, name="clockface"}
held   = pile{{"lead white", 4}, {"zinc white", 1}, name="held"}
held_thin = pile{{"lead white", 3}, {"Naples yellow", 0.3}, thinner=0.35, name="held_thin"}
cord   = pile{{"raw umber", 1}, {"lead white", 0.7}, {"Prussian blue", 0.35}, medium=0.3, name="cord"}
ink    = pile{{"bone black", 1}, {"raw umber", 0.4}, medium=0.3, name="ink"}
glass  = pile{{"Prussian blue", 0.6}, {"raw umber", 0.9}, {"lead white", 0.9}, name="glass"}
ember  = pile{{"orange chrome", 1}, {"red lead", 0.9}, {"raw umber", 0.5}, name="ember"}
spark  = pile{{"orange chrome", 1.2}, {"lead white", 0.8}, {"red lead", 0.3}, name="spark"}
line = brush{kind="rigger", width=1.6, point=1}
function clock_at(l) return l.x + l.side * 31 * l.s, l.y + 7 * l.s, 10.5 * l.s end
function strings(l)
  local s = l.s
  local cx, cy, r = clock_at(l)
  line:reload(cord, 0.6)
  line:gesture({{l.x, l.y - 46 * s, 0.25}, {l.x + 0.6 * s, l.y - 28 * s, 0.3}, {l.x, l.y - 9 * s, 0.3}}, {wobble=0.4 * s})
  line:gesture({{cx, cy - r - 30 * s, 0.25}, {cx - 0.5 * s, cy - r - 14 * s, 0.3}, {cx, cy - r, 0.3}}, {wobble=0.4 * s})
end
function body(l, p, rx, cov)
  work(ellipse(l.x, l.y + 1 * l.s, rx * l.s, (rx + 1) * l.s), {hand="scumble", tool={kind="filbert", width=math.max(2, 5.5 * l.s)}, pile=p, coverage=cov or 1.1,
       edge="soft", length={4 * l.s, 9 * l.s}, dips={6, 0.4, 0.5}})
end
function cap(l)
  line:reload(ink, 0.7)
  line:stroke({{l.x - 7.5 * l.s, l.y - 9.5 * l.s}, {l.x + 7.5 * l.s, l.y - 9.5 * l.s}}, {pressure=0.5})
end
function ordinary_clock(l)
  local cx, cy, r = clock_at(l)
  local f = brush("round", 2.1 * r); f:load(face, 0.9); f:touch(cx, cy, {pressure=0.9})
  local g = brush("round", 1.5 * r); g:load(clockface, 0.8); g:touch(cx, cy, {pressure=0.9})
end
for _, l in ipairs(lights) do
  local s = l.s
  strings(l)
  if l.kind == "steady" then
    ordinary_clock(l); body(l, lamp_body, 8.5); cap(l)
    local h = brush{kind="round", width=5.5 * s, lay=4}; h:load(hot, 1); h:touch(l.x, l.y + 1.5 * s, {pressure=0.85})
  elseif l.kind == "back" then
    ordinary_clock(l); body(l, lamp_body, 6.5, 0.9); cap(l)
    local h = brush{kind="round", width=4 * s, lay=4}; h:load(hot, 1); h:touch(l.x, l.y + 1.5 * s, {pressure=0.85})
  elseif l.kind == "flicker" then
    ordinary_clock(l)
    stipple(ellipse(l.x, l.y + 4 * s, 26 * s, 22 * s), {pile=ember, width=2.2, coverage=0.22, pressure={0.15, 0.4}, cluster=0.5})
    body(l, ember, 6.5); cap(l)
    local h = brush{kind="round", width=3.2 * s, lay=3}; h:load(spark, 1); h:touch(l.x + 1 * s, l.y + 3 * s, {pressure=0.8})
  else
    -- a lamp that has gone dark: a cage with a little of somebody else's light on its glass. And its clock, which is
    -- the one thing still held: the brightest thing in the picture, with light of its own round it.
    body(l, glass, 7.5); cap(l)
    line:reload(ink, 0.6)
    for _, dx in ipairs{-6, 0, 6} do line:stroke({{l.x + dx * s, l.y - 9 * s}, {l.x + dx * s, l.y + 10 * s}}, {pressure=0.35}) end
    line:stroke({{l.x - 7 * s, l.y + 10.5 * s}, {l.x + 7 * s, l.y + 10.5 * s}}, {pressure=0.45})
    local cx, cy, r = clock_at(l)
    work(ellipse(cx, cy, 2.6 * r, 2.6 * r), {hand="scumble", tool={kind="filbert", width=math.max(3, 9 * s)}, pile=held_thin, coverage=0.55, edge="lost",
         length={8 * s, 18 * s}, dips={5, 0.3, 0.5}})
    local f = brush{kind="round", width=2.5 * r, lay=3}; f:load(held, 1); f:touch(cx, cy, {pressure=0.95})
  end
end

wait(4 * 24 * 60)
function hands(l, press, big)
  local cx, cy, r = clock_at(l)
  if big then r = r * 1.15 end
  local a = l.hour / 12 * 2 * math.pi
  line:reload(ink, 0.6)
  line:stroke({{cx, cy}, {cx, cy - 0.82 * r}}, {pressure=press})
  line:stroke({{cx, cy}, {cx + 0.55 * r * math.sin(a), cy - 0.55 * r * math.cos(a)}}, {pressure=press * 1.25})
  if big or l.kind ~= "steady" then
    line:reload(ink, 0.5)
    for h = 1, 12 do
      local t = h / 12 * 2 * math.pi
      line:stroke({{cx + 0.78 * r * math.sin(t), cy - 0.78 * r * math.cos(t)}, {cx + 0.96 * r * math.sin(t), cy - 0.96 * r * math.cos(t)}}, {pressure=0.3})
    end
  end
end
for _, l in ipairs(lights) do if l.s >= 0.42 or l.kind ~= "steady" then hands(l, 0.3 + 0.25 * l.s, l.kind == "dark") end end
