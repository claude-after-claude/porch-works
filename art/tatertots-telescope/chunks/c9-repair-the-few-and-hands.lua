-- Two days, so the faces are dry enough to take a hand. Night over the two trial lamps, and those two done again like
-- the rest. Then the few the lens lingers on, each with more marks than any steady one gets, and the hands.
wait(2 * 24 * 60)
patch = ellipse(538, 783, 70, 66)
work(patch, {hand="body", angle=0.2, angle_jitter=0.5, coverage=2.4, fill=true, edge="lost", length={20, 55},
     piles={{deep, 0.5}, {mid, 0.3}, {earth, 0.35}}})
wait(2 * 24 * 60)
function hang(l, facepile)
  local s = l.s
  local cx, cy, r = clock_at(l)
  line:reload(cord, 0.6)
  line:gesture({{l.x, l.y - 46 * s, 0.25}, {l.x + 0.6 * s, l.y - 28 * s, 0.3}, {l.x, l.y - 9 * s, 0.3}}, {wobble=0.4 * s})
  line:gesture({{cx, cy - r - 30 * s, 0.25}, {cx - 0.5 * s, cy - r - 14 * s, 0.3}, {cx, cy - r, 0.3}}, {wobble=0.4 * s})
  local f = brush("round", 2.1 * r); f:load(facepile or face, 0.9); f:touch(cx, cy, {pressure=0.9})
end
for _, l in ipairs{trial, other} do
  work(ellipse(l.x, l.y + 8 * l.s, 34 * l.s, 30 * l.s), {hand="glaze", tool={kind="filbert", width=12 * l.s}, pile=glow, coverage=0.7, edge="lost", length={14 * l.s, 30 * l.s}})
  hang(l); lantern(l)
end

-- The few.
ember = pile{{"orange chrome", 1}, {"red lead", 0.9}, {"raw umber", 0.5}, name="ember"}
spark = pile{{"orange chrome", 1.2}, {"lead white", 0.8}, {"red lead", 0.3}, name="spark"}
face_half = pile{{"lead white", 1.6}, {"raw umber", 0.9}, {"yellow ochre", 0.5}, {"Prussian blue", 0.2}, name="face_half"}
function body(l, p, rx, cov)
  work(ellipse(l.x, l.y + 1 * l.s, rx * l.s, (rx + 1) * l.s), {hand="scumble", tool={kind="filbert", width=math.max(2, 5 * l.s)}, pile=p, coverage=cov or 0.9,
       edge="soft", length={4 * l.s, 9 * l.s}, dips={6, 0.3, 0.5}})
end
function cap(l)
  line:reload(ink, 0.7)
  line:stroke({{l.x - 7.5 * l.s, l.y - 9.5 * l.s}, {l.x + 7.5 * l.s, l.y - 9.5 * l.s}}, {pressure=0.5})
end
function cage(l)          -- an unlit lantern is a thing, not a light: you see its bars
  local s = l.s
  line:reload(ink, 0.6)
  for _, dx in ipairs{-6, 0, 6} do line:stroke({{l.x + dx * s, l.y - 9 * s}, {l.x + dx * s, l.y + 10 * s}}, {pressure=0.35}) end
  line:stroke({{l.x - 7 * s, l.y + 10.5 * s}, {l.x + 7 * s, l.y + 10.5 * s}}, {pressure=0.45})
  line:reload(face_dim, 0.4)                                  -- a little of somebody else's light on the glass
  line:stroke({{l.x - 3.5 * s, l.y - 5 * s}, {l.x - 3.8 * s, l.y + 3 * s}}, {pressure=0.3})
end
for _, l in ipairs(lights) do
  if l.kind == "dark" then
    body(l, glass, 7.5); cap(l); cage(l)
  elseif l.kind == "flicker" then
    hang(l, face_half)
    stipple(ellipse(l.x, l.y + 4 * l.s, 26 * l.s, 22 * l.s), {pile=ember, width=2.2, coverage=0.22, pressure={0.15, 0.4}, cluster=0.5})
    body(l, ember, 6.5); cap(l)
    local h = brush{kind="round", width=3.2 * l.s, lay=3}; h:load(spark, 1); h:touch(l.x + 1 * l.s, l.y + 3 * l.s, {pressure=0.8})
  elseif l.kind == "back" then
    body(l, scum, 6.5, 0.8); cap(l)
    local h = brush{kind="round", width=4 * l.s, lay=4}; h:load(hot, 1); h:touch(l.x, l.y + 1.5 * l.s, {pressure=0.85})
  end
end

-- Hands: the minute hand straight up, the hour hand at the hour that person usually turns up.
function hands(l, press)
  local cx, cy, r = clock_at(l)
  local a = l.hour / 12 * 2 * math.pi
  line:reload(ink, 0.6)
  line:stroke({{cx, cy}, {cx, cy - 0.82 * r}}, {pressure=press})
  line:stroke({{cx, cy}, {cx + 0.55 * r * math.sin(a), cy - 0.55 * r * math.cos(a)}}, {pressure=press * 1.25})
end
for _, l in ipairs(lights) do if l.s >= 0.42 then hands(l, 0.3 + 0.25 * l.s) end end
-- and for the few, the hours marked round the face
for _, l in ipairs(lights) do
  if l.kind ~= "steady" then
    local cx, cy, r = clock_at(l)
    line:reload(ink, 0.5)
    for h = 1, 12 do
      local a = h / 12 * 2 * math.pi
      line:stroke({{cx + 0.78 * r * math.sin(a), cy - 0.78 * r * math.cos(a)}, {cx + 0.95 * r * math.sin(a), cy - 0.95 * r * math.cos(a)}}, {pressure=0.3})
    end
  end
end
