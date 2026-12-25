-- What the scumble made is not a halo but a lantern: a warm body with a hot middle. Keep that, smaller, for every
-- steady lamp. The clocks keep their white as a rim and take a lit tan in the middle.
function lantern(l)
  local s = l.s
  work(ellipse(l.x, l.y + 1 * s, 8.5 * s, 9.5 * s), {hand="scumble", tool={kind="filbert", width=math.max(2, 5.5 * s)}, pile=scum, coverage=0.9,
       edge="soft", length={4 * s, 9 * s}, dips={6, 0.3, 0.5}})
  local h = brush{kind="round", width=5.5 * s, lay=4}; h:load(hot, 1)
  h:touch(l.x, l.y + 1.5 * s, {pressure=0.85})
  line:reload(ink, 0.7)
  line:stroke({{l.x - 7.5 * s, l.y - 9.5 * s}, {l.x + 7.5 * s, l.y - 9.5 * s}}, {pressure=0.5})
  local cx, cy, r = clock_at(l)
  local f = brush("round", 1.5 * r); f:load(clockface, 0.8)
  f:touch(cx, cy, {pressure=0.9})
end
n = 0
for _, l in ipairs(lights) do if l.kind == "steady" and not l.done then lantern(l); l.done = true; n = n + 1 end end
print(n)
