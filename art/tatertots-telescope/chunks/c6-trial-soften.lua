-- The bloom is a hard disc. Smear it, the wet lamp and the wet clock together with a clean blender, then strike the
-- clock and the lamp again on top, crisp: the clock in a lit tan, smaller than before.
clockface = pile{{"lead white", 2}, {"yellow ochre", 1.1}, {"raw umber", 0.7}, name="clockface"}
function restrike(l)
  local s = l.s
  local cx, cy, r = clock_at(l)
  local f = brush("round", 1.7 * r); f:load(clockface, 0.9)
  f:touch(cx, cy, {pressure=0.9})
  local c = brush{kind="round", width=11 * s, lay=3}; c:load(lamp, 1)
  c:touch(l.x, l.y, {pressure=0.9, drag={0, 5 * s}})
  local h = brush{kind="round", width=5.5 * s, lay=4}; h:load(hot, 1)
  h:touch(l.x, l.y + 1.5 * s, {pressure=0.85})
  line:reload(ink, 0.7)
  line:stroke({{l.x - 7 * s, l.y - 8.5 * s}, {l.x + 7 * s, l.y - 8.5 * s}}, {pressure=0.5})
end
blend(ellipse(trial.x + trial.side * 8 * trial.s, trial.y + 2 * trial.s, 58 * trial.s, 50 * trial.s), {angle=0.5})
restrike(trial)
